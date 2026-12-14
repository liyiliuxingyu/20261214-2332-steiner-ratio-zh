#!/usr/bin/env bash

set -euo pipefail

readonly GEOSTEINER_VERSION="5.3"
readonly GEOSTEINER_ARCHIVE="geosteiner-${GEOSTEINER_VERSION}.tar.gz"
# The official archive is currently served over HTTP, so its exact bytes are
# pinned below and verified before extraction.
readonly GEOSTEINER_URL="http://www.geosteiner.com/${GEOSTEINER_ARCHIVE}"
readonly GEOSTEINER_SHA256="668bb0a55b51801f248066fddfcc48b464ccddfbeb45a28482fa7f9291b0a402"

readonly SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
readonly INSTALL_DIR="${GEOSTEINER_INSTALL_DIR:-${SCRIPT_DIR}/geosteiner-${GEOSTEINER_VERSION}}"

die() {
	printf 'error: %s\n' "$*" >&2
	exit 1
}

require_command() {
	command -v "$1" >/dev/null 2>&1 || die "required command not found: $1"
}

compute_sha256() {
	local file=$1
	if command -v sha256sum >/dev/null 2>&1; then
		sha256sum "$file" | awk '{print $1}'
	elif command -v shasum >/dev/null 2>&1; then
		shasum -a 256 "$file" | awk '{print $1}'
	else
		die "sha256sum or shasum is required"
	fi
}

download() {
	local url=$1
	local output=$2
	if command -v curl >/dev/null 2>&1; then
		curl \
			--fail \
			--location \
			--proto '=http,https' \
			--proto-redir '=http,https' \
			--retry 3 \
			--retry-delay 2 \
			--show-error \
			--silent \
			--output "$output" \
			"$url"
	elif command -v wget >/dev/null 2>&1; then
		wget --quiet --output-document="$output" "$url"
	else
		die "curl or wget is required"
	fi
}

require_command awk
require_command make
require_command mktemp
require_command tar

if ! command -v cc >/dev/null 2>&1 && ! command -v gcc >/dev/null 2>&1; then
	die "a C compiler (cc or gcc) is required"
fi

if ! command -v libtool >/dev/null 2>&1 && ! command -v glibtool >/dev/null 2>&1; then
	die "libtool is required (on Debian/Ubuntu, install libtool-bin)"
fi

[[ ! -e "$INSTALL_DIR" ]] || die "destination already exists: $INSTALL_DIR"

readonly TEMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/geosteiner-install.XXXXXX")"
remove_install_dir=false

cleanup() {
	rm -rf -- "$TEMP_DIR"
	if [[ "$remove_install_dir" == true ]]; then
		rm -rf -- "$INSTALL_DIR"
	fi
}
trap cleanup EXIT

readonly ARCHIVE_PATH="${TEMP_DIR}/${GEOSTEINER_ARCHIVE}"

printf 'Downloading GeoSteiner %s from %s\n' "$GEOSTEINER_VERSION" "$GEOSTEINER_URL"
download "$GEOSTEINER_URL" "$ARCHIVE_PATH"

actual_sha256="$(compute_sha256 "$ARCHIVE_PATH")"
if [[ "$actual_sha256" != "$GEOSTEINER_SHA256" ]]; then
	die "SHA-256 mismatch: expected $GEOSTEINER_SHA256, got $actual_sha256"
fi
printf 'Verified SHA-256: %s\n' "$actual_sha256"

tar --no-same-owner -xzf "$ARCHIVE_PATH" -C "$TEMP_DIR"
readonly EXTRACTED_DIR="${TEMP_DIR}/geosteiner-${GEOSTEINER_VERSION}"
[[ -f "${EXTRACTED_DIR}/configure" ]] || die "archive has an unexpected directory layout"
[[ -f "${EXTRACTED_DIR}/LICENSE" ]] || die "archive does not contain its license"

mkdir -p "$(dirname -- "$INSTALL_DIR")"
mv -- "$EXTRACTED_DIR" "$INSTALL_DIR"
remove_install_dir=true

printf 'Building GeoSteiner %s in %s\n' "$GEOSTEINER_VERSION" "$INSTALL_DIR"
(
	cd -- "$INSTALL_DIR"
	./configure
	# The upstream Makefile has incomplete dependencies for parallel builds.
	make
)

remove_install_dir=false
printf 'GeoSteiner %s installed successfully.\n' "$GEOSTEINER_VERSION"
