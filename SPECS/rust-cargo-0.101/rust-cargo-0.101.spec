# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo
%global full_version 0.101.0
%global pkgname cargo-0.101

Name:           rust-cargo-0.101
Version:        0.101.0
Release:        %autorelease
Summary:        Rust crate "cargo"
License:        MIT OR Apache-2.0
URL:            https://doc.rust-lang.org/cargo/index.html
#!RemoteAsset:  sha256:c6c1327f8e79d54291c59972479bbe14f0ff6ddf72dff2b6d5501affb5061ffa
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anstream-1/default) >= 1.0.0
Requires:       crate(anstyle-1/default) >= 1.0.14
Requires:       crate(anstyle-progress-0.1/default) >= 0.1.0
Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(async-trait-0.1/default) >= 0.1.89
Requires:       crate(base64-0.23/default) >= 0.23.0
Requires:       crate(blake3-1/default) >= 1.8.4
Requires:       crate(cargo-credential-0.4/default) >= 0.4.11
Requires:       crate(cargo-credential-libsecret-0.5/default) >= 0.5.11
Requires:       crate(cargo-credential-macos-keychain-0.4/default) >= 0.4.26
Requires:       crate(cargo-credential-wincred-0.4/default) >= 0.4.26
Requires:       crate(cargo-platform-0.3/default) >= 0.3.3
Requires:       crate(cargo-util-0.2/default) >= 0.2.33
Requires:       crate(cargo-util-schemas-0.15/default) >= 0.15.0
Requires:       crate(cargo-util-terminal-0.1/default) >= 0.1.3
Requires:       crate(clap-4/default) >= 4.6.0
Requires:       crate(clap-4/wrap-help) >= 4.6.0
Requires:       crate(clap-complete-4/default) >= 4.6.0
Requires:       crate(clap-complete-4/unstable-dynamic) >= 4.6.0
Requires:       crate(color-print-0.3/default) >= 0.3.7
Requires:       crate(crates-io-0.41/default) >= 0.41.3
Requires:       crate(curl-0.4/default) >= 0.4.49
Requires:       crate(curl-0.4/http2) >= 0.4.49
Requires:       crate(curl-sys-0.4/default) >= 0.4.88
Requires:       crate(filetime-0.2/default) >= 0.2.27
Requires:       crate(flate2-1) >= 1.1.9
Requires:       crate(flate2-1/zlib-rs) >= 1.1.9
Requires:       crate(futures-0.3/async-await) >= 0.3.32
Requires:       crate(futures-0.3/executor) >= 0.3.32
Requires:       crate(futures-0.3/std) >= 0.3.32
Requires:       crate(futures-timer-3/default) >= 3.0.3
Requires:       crate(git2-0.21/default) >= 0.21.0
Requires:       crate(git2-0.21/https) >= 0.21.0
Requires:       crate(git2-0.21/ssh) >= 0.21.0
Requires:       crate(git2-curl-0.22/default) >= 0.22.0
Requires:       crate(gix-0.85/dirwalk) >= 0.85.0
Requires:       crate(gix-0.85/parallel) >= 0.85.0
Requires:       crate(gix-0.85/progress-tree) >= 0.85.0
Requires:       crate(gix-0.85/sha1) >= 0.85.0
Requires:       crate(gix-0.85/status) >= 0.85.0
Requires:       crate(glob-0.3/default) >= 0.3.3
Requires:       crate(heck-0.5/default) >= 0.5.0
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(hmac-0.13/default) >= 0.13.0
Requires:       crate(home-0.5/default) >= 0.5.12
Requires:       crate(http-1/default) >= 1.4.0
Requires:       crate(http-auth-0.1) >= 0.1.10
Requires:       crate(ignore-0.4/default) >= 0.4.25
Requires:       crate(im-rc-15/default) >= 15.1.0
Requires:       crate(indexmap-2/default) >= 2.13.0
Requires:       crate(itertools-0.15/default) >= 0.15.0
Requires:       crate(jiff-0.2/serde) >= 0.2.23
Requires:       crate(jiff-0.2/std) >= 0.2.23
Requires:       crate(jobserver-0.1/default) >= 0.1.34
Requires:       crate(libc-0.2/default) >= 0.2.184
Requires:       crate(libgit2-sys-0.18/default) >= 0.18.5
Requires:       crate(memchr-2/default) >= 2.8.0
Requires:       crate(opener-0.8/default) >= 0.8.4
Requires:       crate(os-info-3) >= 3.14.0
Requires:       crate(pathdiff-0.2/default) >= 0.2.3
Requires:       crate(portable-atomic-1/default) >= 1.13.1
Requires:       crate(rand-0.10/default) >= 0.10.1
Requires:       crate(regex-1/default) >= 1.12.3
Requires:       crate(rusqlite-0.40/bundled) >= 0.40.0
Requires:       crate(rusqlite-0.40/default) >= 0.40.0
Requires:       crate(rusqlite-0.40/fallible-uint) >= 0.40.0
Requires:       crate(rustc-hash-2/default) >= 2.1.2
Requires:       crate(rustc-stable-hash-0.1/default) >= 0.1.2
Requires:       crate(rustfix-0.9/default) >= 0.9.8
Requires:       crate(same-file-1/default) >= 1.0.6
Requires:       crate(semver-1/default) >= 1.0.27
Requires:       crate(semver-1/serde) >= 1.0.27
Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-1/derive) >= 1.0.228
Requires:       crate(serde-ignored-0.1/default) >= 0.1.14
Requires:       crate(serde-json-1/default) >= 1.0.149
Requires:       crate(serde-json-1/raw-value) >= 1.0.149
Requires:       crate(serde-untagged-0.1/default) >= 0.1.9
Requires:       crate(sha1-0.11/default) >= 0.11.0
Requires:       crate(shell-escape-0.1/default) >= 0.1.5
Requires:       crate(tar-0.4) >= 0.4.45
Requires:       crate(tempfile-3/default) >= 3.27.0
Requires:       crate(thiserror-2/default) >= 2.0.18
Requires:       crate(time-0.3/default) >= 0.3.47
Requires:       crate(time-0.3/formatting) >= 0.3.47
Requires:       crate(time-0.3/parsing) >= 0.3.47
Requires:       crate(time-0.3/serde) >= 0.3.47
Requires:       crate(toml-1/display) >= 1.1.5
Requires:       crate(toml-1/parse) >= 1.1.5
Requires:       crate(toml-1/preserve-order) >= 1.1.5
Requires:       crate(toml-1/serde) >= 1.1.5
Requires:       crate(toml-1/std) >= 1.1.5
Requires:       crate(toml-edit-0.25/default) >= 0.25.10
Requires:       crate(toml-edit-0.25/serde) >= 0.25.10
Requires:       crate(toml-parser-1/default) >= 1.1.2
Requires:       crate(toml-writer-1/default) >= 1.1.1
Requires:       crate(tracing-0.1/attributes) >= 0.1.44
Requires:       crate(tracing-0.1/std) >= 0.1.44
Requires:       crate(tracing-chrome-0.7/default) >= 0.7.2
Requires:       crate(tracing-subscriber-0.3/default) >= 0.3.23
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.23
Requires:       crate(unicase-2/default) >= 2.9.0
Requires:       crate(unicode-ident-1/default) >= 1.0.24
Requires:       crate(unicode-width-0.2/default) >= 0.2.2
Requires:       crate(url-2/default) >= 2.5.8
Requires:       crate(walkdir-2/default) >= 2.5.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-security) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-console) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-io) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-jobobjects) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-threading) >= 0.61.0
Requires:       crate(winnow-1/default) >= 1.0.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "cargo"

%package     -n %{name}+all-static
Summary:        Package manager for Rust - feature "all-static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/vendored-libgit2) = %{version}
Requires:       crate(%{pkgname}/vendored-openssl) = %{version}
Requires:       crate(curl-0.4/force-system-lib-on-osx) >= 0.4.49
Requires:       crate(curl-0.4/http2) >= 0.4.49
Requires:       crate(curl-0.4/static-curl) >= 0.4.49
Provides:       crate(%{pkgname}/all-static) = %{version}

%description -n %{name}+all-static
This metapackage enables feature "all-static" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+http-transport-curl
Summary:        Package manager for Rust - feature "http-transport-curl" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-0.85/blocking-http-transport-curl) >= 0.85.0
Requires:       crate(gix-0.85/dirwalk) >= 0.85.0
Requires:       crate(gix-0.85/parallel) >= 0.85.0
Requires:       crate(gix-0.85/progress-tree) >= 0.85.0
Requires:       crate(gix-0.85/sha1) >= 0.85.0
Requires:       crate(gix-0.85/status) >= 0.85.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/http-transport-curl) = %{version}

%description -n %{name}+http-transport-curl
This metapackage enables feature "http-transport-curl" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+http-transport-reqwest
Summary:        Package manager for Rust - feature "http-transport-reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-0.85/blocking-http-transport-reqwest) >= 0.85.0
Requires:       crate(gix-0.85/dirwalk) >= 0.85.0
Requires:       crate(gix-0.85/parallel) >= 0.85.0
Requires:       crate(gix-0.85/progress-tree) >= 0.85.0
Requires:       crate(gix-0.85/sha1) >= 0.85.0
Requires:       crate(gix-0.85/status) >= 0.85.0
Provides:       crate(%{pkgname}/http-transport-reqwest) = %{version}

%description -n %{name}+http-transport-reqwest
This metapackage enables feature "http-transport-reqwest" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+openssl
Summary:        Package manager for Rust - feature "openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(openssl-0.10/default) >= 0.10.76
Provides:       crate(%{pkgname}/openssl) = %{version}

%description -n %{name}+openssl
This metapackage enables feature "openssl" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+openssl-src
Summary:        Package manager for Rust - feature "openssl-src"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(openssl-src-300/default) >= 300.6.0
Provides:       crate(%{pkgname}/openssl-src) = %{version}

%description -n %{name}+openssl-src
This metapackage enables feature "openssl-src" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vendored-libgit2
Summary:        Package manager for Rust - feature "vendored-libgit2"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libgit2-sys-0.18/vendored) >= 0.18.5
Provides:       crate(%{pkgname}/vendored-libgit2) = %{version}

%description -n %{name}+vendored-libgit2
This metapackage enables feature "vendored-libgit2" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vendored-openssl
Summary:        Package manager for Rust - feature "vendored-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(openssl-0.10/vendored) >= 0.10.76
Provides:       crate(%{pkgname}/vendored-openssl) = %{version}

%description -n %{name}+vendored-openssl
This metapackage enables feature "vendored-openssl" for the Rust cargo crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
