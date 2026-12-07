# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix
%global full_version 0.90.0
%global pkgname gix-0.90

Name:           rust-gix-0.90
Version:        0.90.0
Release:        %autorelease
Summary:        Rust crate "gix"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:b92b20c1560511a9014b16e29db2f3c6f0580d4fe289b70f41131277b065a3b0
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-actor-0.44/default) >= 0.44.1
Requires:       crate(gix-commitgraph-0.42/default) >= 0.42.0
Requires:       crate(gix-config-0.62/default) >= 0.62.1
Requires:       crate(gix-date-0.18/default) >= 0.18.1
Requires:       crate(gix-diff-0.70) >= 0.70.0
Requires:       crate(gix-discover-0.57/default) >= 0.57.1
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-glob-0.29/default) >= 0.29.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-hashtable-0.18/default) >= 0.18.0
Requires:       crate(gix-lock-26/default) >= 26.0.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-odb-0.87/default) >= 0.87.0
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-parallel-0.50/once-cell) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-protocol-0.68/default) >= 0.68.0
Requires:       crate(gix-quote-0.10/default) >= 0.10.1
Requires:       crate(gix-ref-0.69/default) >= 0.69.1
Requires:       crate(gix-refspec-0.47/default) >= 0.47.1
Requires:       crate(gix-revision-0.52) >= 0.52.0
Requires:       crate(gix-revwalk-0.38/default) >= 0.38.0
Requires:       crate(gix-sec-0.16/default) >= 0.16.0
Requires:       crate(gix-shallow-0.15/default) >= 0.15.1
Requires:       crate(gix-tempfile-26) >= 26.0.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-traverse-0.64/default) >= 0.64.0
Requires:       crate(gix-url-0.40/default) >= 0.40.1
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-validate-0.13/default) >= 0.13.1
Requires:       crate(gix-zlib-0.4/default) >= 0.4.0
Requires:       crate(nonempty-0.12/default) >= 0.12.0
Requires:       crate(smallvec-1/default) >= 1.15.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix"

%package     -n %{name}+anyhow
Summary:        Interact with git repositories just like git would - feature "anyhow"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/anyhow) >= 0.5.2
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Provides:       crate(%{pkgname}/anyhow) = %{version}

%description -n %{name}+anyhow
This metapackage enables feature "anyhow" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-network-client
Summary:        Interact with git repositories just like git would - feature "async-network-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/credentials) = %{version}
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/streaming-input) >= 0.77.0
Requires:       crate(gix-protocol-0.68/async-client) >= 0.68.0
Requires:       crate(gix-transport-0.62/default) >= 0.62.0
Provides:       crate(%{pkgname}/async-network-client) = %{version}

%description -n %{name}+async-network-client
This metapackage enables feature "async-network-client" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-network-client-async-std
Summary:        Interact with git repositories just like git would - feature "async-network-client-async-std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-network-client) = %{version}
Requires:       crate(%{pkgname}/async-std) = %{version}
Requires:       crate(gix-transport-0.62/async-std) >= 0.62.0
Provides:       crate(%{pkgname}/async-network-client-async-std) = %{version}

%description -n %{name}+async-network-client-async-std
This metapackage enables feature "async-network-client-async-std" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-std
Summary:        Interact with git repositories just like git would - feature "async-std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-std-1/default) >= 1.12.0
Provides:       crate(%{pkgname}/async-std) = %{version}

%description -n %{name}+async-std
This metapackage enables feature "async-std" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+attributes
Summary:        Interact with git repositories just like git would - feature "attributes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/command) = %{version}
Requires:       crate(%{pkgname}/excludes) = %{version}
Requires:       crate(gix-attributes-0.37/default) >= 0.37.1
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-pathspec-0.22/default) >= 0.22.1
Requires:       crate(gix-submodule-0.36/default) >= 0.36.1
Requires:       crate(gix-worktree-0.59/attributes) >= 0.59.0
Provides:       crate(%{pkgname}/attributes) = %{version}

%description -n %{name}+attributes
This metapackage enables feature "attributes" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+auto-chain-error
Summary:        Interact with git repositories just like git would - feature "auto-chain-error"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/auto-chain-error) >= 0.5.2
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Provides:       crate(%{pkgname}/auto-chain-error) = %{version}

%description -n %{name}+auto-chain-error
This metapackage enables feature "auto-chain-error" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+basic
Summary:        Interact with git repositories just like git would - feature "basic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blob-diff) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Requires:       crate(%{pkgname}/revision) = %{version}
Provides:       crate(%{pkgname}/basic) = %{version}

%description -n %{name}+basic
This metapackage enables feature "basic" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blame
Summary:        Interact with git repositories just like git would - feature "blame"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blob-diff) = %{version}
Requires:       crate(gix-blame-0.20/default) >= 0.20.0
Provides:       crate(%{pkgname}/blame) = %{version}

%description -n %{name}+blame
This metapackage enables feature "blame" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blob-diff
Summary:        Interact with git repositories just like git would - feature "blob-diff"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(gix-diff-0.70/blob) >= 0.70.0
Provides:       crate(%{pkgname}/blob-diff) = %{version}

%description -n %{name}+blob-diff
This metapackage enables feature "blob-diff" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-network-client) = %{version}
Requires:       crate(gix-transport-0.62/http-client-curl) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}

%description -n %{name}+blocking-http-transport-curl
This metapackage enables feature "blocking-http-transport-curl" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl-openssl
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}
Requires:       crate(gix-transport-0.62/http-client-curl-openssl) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-curl-openssl) = %{version}

%description -n %{name}+blocking-http-transport-curl-openssl
This metapackage enables feature "blocking-http-transport-curl-openssl" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl-rustls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}
Requires:       crate(gix-transport-0.62/http-client-curl-rust-tls) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-curl-rustls) = %{version}

%description -n %{name}+blocking-http-transport-curl-rustls
This metapackage enables feature "blocking-http-transport-curl-rustls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-network-client) = %{version}
Requires:       crate(gix-transport-0.62/http-client-reqwest) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}

%description -n %{name}+blocking-http-transport-reqwest
This metapackage enables feature "blocking-http-transport-reqwest" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-native-tls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-native-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.62/http-client-reqwest-native-tls) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-native-tls) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-native-tls
This metapackage enables feature "blocking-http-transport-reqwest-native-tls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-rust-tls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-rust-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.62/http-client-reqwest-rust-tls) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-rust-tls) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-rust-tls
This metapackage enables feature "blocking-http-transport-reqwest-rust-tls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-rust-tls-trust-dns
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-rust-tls-trust-dns"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.62/http-client-reqwest-rust-tls-trust-dns) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-rust-tls-trust-dns) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-rust-tls-trust-dns
This metapackage enables feature "blocking-http-transport-reqwest-rust-tls-trust-dns" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-network-client
Summary:        Interact with git repositories just like git would - feature "blocking-network-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/credentials) = %{version}
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/streaming-input) >= 0.77.0
Requires:       crate(gix-protocol-0.68/blocking-client) >= 0.68.0
Requires:       crate(gix-transport-0.62/default) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-network-client) = %{version}

%description -n %{name}+blocking-network-client
This metapackage enables feature "blocking-network-client" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cache-efficiency-debug
Summary:        Interact with git repositories just like git would - feature "cache-efficiency-debug"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.1
Requires:       crate(gix-utils-0.5/cache-efficiency-debug) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Provides:       crate(%{pkgname}/cache-efficiency-debug) = %{version}

%description -n %{name}+cache-efficiency-debug
This metapackage enables feature "cache-efficiency-debug" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+comfort
Summary:        Interact with git repositories just like git would - feature "comfort"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/progress-unit-bytes) = %{version}
Requires:       crate(%{pkgname}/progress-unit-human-numbers) = %{version}
Provides:       crate(%{pkgname}/comfort) = %{version}

%description -n %{name}+comfort
This metapackage enables feature "comfort" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+command
Summary:        Interact with git repositories just like git would - feature "command"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-object-0.66/signature) >= 0.66.1
Provides:       crate(%{pkgname}/command) = %{version}

%description -n %{name}+command
This metapackage enables feature "command" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+credentials
Summary:        Interact with git repositories just like git would - feature "credentials"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-credentials-0.42/default) >= 0.42.1
Requires:       crate(gix-negotiate-0.38/default) >= 0.38.0
Requires:       crate(gix-prompt-0.19/default) >= 0.19.1
Provides:       crate(%{pkgname}/credentials) = %{version}

%description -n %{name}+credentials
This metapackage enables feature "credentials" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Interact with git repositories just like git would - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/auto-chain-error) = %{version}
Requires:       crate(%{pkgname}/basic) = %{version}
Requires:       crate(%{pkgname}/comfort) = %{version}
Requires:       crate(%{pkgname}/extras) = %{version}
Requires:       crate(%{pkgname}/max-performance) = %{version}
Requires:       crate(%{pkgname}/sha1) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+dirwalk
Summary:        Interact with git repositories just like git would - feature "dirwalk"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/excludes) = %{version}
Requires:       crate(gix-dir-0.32/default) >= 0.32.0
Provides:       crate(%{pkgname}/dirwalk) = %{version}

%description -n %{name}+dirwalk
This metapackage enables feature "dirwalk" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Interact with git repositories just like git would - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+error-print-location
Summary:        Interact with git repositories just like git would - feature "error-print-location"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/error-print-location) >= 0.5.2
Provides:       crate(%{pkgname}/error-print-location) = %{version}

%description -n %{name}+error-print-location
This metapackage enables feature "error-print-location" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+excludes
Summary:        Interact with git repositories just like git would - feature "excludes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Requires:       crate(gix-ignore-0.24/default) >= 0.24.0
Requires:       crate(gix-worktree-0.59) >= 0.59.0
Provides:       crate(%{pkgname}/excludes) = %{version}

%description -n %{name}+excludes
This metapackage enables feature "excludes" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+extras
Summary:        Interact with git repositories just like git would - feature "extras"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/blame) = %{version}
Requires:       crate(%{pkgname}/credentials) = %{version}
Requires:       crate(%{pkgname}/dirwalk) = %{version}
Requires:       crate(%{pkgname}/excludes) = %{version}
Requires:       crate(%{pkgname}/interrupt) = %{version}
Requires:       crate(%{pkgname}/mailmap) = %{version}
Requires:       crate(%{pkgname}/merge) = %{version}
Requires:       crate(%{pkgname}/notes) = %{version}
Requires:       crate(%{pkgname}/revparse-regex) = %{version}
Requires:       crate(%{pkgname}/status) = %{version}
Requires:       crate(%{pkgname}/worktree-archive) = %{version}
Requires:       crate(%{pkgname}/worktree-mutation) = %{version}
Requires:       crate(%{pkgname}/worktree-stream) = %{version}
Provides:       crate(%{pkgname}/extras) = %{version}

%description -n %{name}+extras
This metapackage enables feature "extras" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-archive
Summary:        Interact with git repositories just like git would - feature "gix-archive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-archive-0.39) >= 0.39.0
Provides:       crate(%{pkgname}/gix-archive) = %{version}

%description -n %{name}+gix-archive
This metapackage enables feature "gix-archive" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-status
Summary:        Interact with git repositories just like git would - feature "gix-status"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-status-0.37/default) >= 0.37.0
Requires:       crate(gix-status-0.37/worktree-rewrites) >= 0.37.0
Provides:       crate(%{pkgname}/gix-status) = %{version}

%description -n %{name}+gix-status
This metapackage enables feature "gix-status" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-worktree-stream
Summary:        Interact with git repositories just like git would - feature "gix-worktree-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-worktree-stream-0.39/default) >= 0.39.0
Provides:       crate(%{pkgname}/gix-worktree-stream) = %{version}

%description -n %{name}+gix-worktree-stream
This metapackage enables feature "gix-worktree-stream" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hp-tempfile-registry
Summary:        Interact with git repositories just like git would - feature "hp-tempfile-registry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-tempfile-26/hp-hashmap) >= 26.0.0
Provides:       crate(%{pkgname}/hp-tempfile-registry) = %{version}

%description -n %{name}+hp-tempfile-registry
This metapackage enables feature "hp-tempfile-registry" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+index
Summary:        Interact with git repositories just like git would - feature "index"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Provides:       crate(%{pkgname}/index) = %{version}

%description -n %{name}+index
This metapackage enables feature "index" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+interrupt
Summary:        Interact with git repositories just like git would - feature "interrupt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-tempfile-26/signals) >= 26.0.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(signal-hook-0.4) >= 0.4.3
Provides:       crate(%{pkgname}/interrupt) = %{version}

%description -n %{name}+interrupt
This metapackage enables feature "interrupt" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+mailmap
Summary:        Interact with git repositories just like git would - feature "mailmap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/revision) = %{version}
Requires:       crate(gix-mailmap-0.36/default) >= 0.36.1
Provides:       crate(%{pkgname}/mailmap) = %{version}

%description -n %{name}+mailmap
This metapackage enables feature "mailmap" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+max-control
Summary:        Interact with git repositories just like git would - feature "max-control" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/pack-cache-lru-dynamic) = %{version}
Requires:       crate(%{pkgname}/pack-cache-lru-static) = %{version}
Requires:       crate(%{pkgname}/parallel) = %{version}
Provides:       crate(%{pkgname}/max-control) = %{version}
Provides:       crate(%{pkgname}/max-performance) = %{version}

%description -n %{name}+max-control
This metapackage enables feature "max-control" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "max-performance" feature.

%package     -n %{name}+merge
Summary:        Interact with git repositories just like git would - feature "merge"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/blob-diff) = %{version}
Requires:       crate(gix-merge-0.23) >= 0.23.0
Provides:       crate(%{pkgname}/merge) = %{version}

%description -n %{name}+merge
This metapackage enables feature "merge" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+notes
Summary:        Interact with git repositories just like git would - feature "notes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-note-0.3/default) >= 0.3.1
Provides:       crate(%{pkgname}/notes) = %{version}

%description -n %{name}+notes
This metapackage enables feature "notes" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-dynamic
Summary:        Interact with git repositories just like git would - feature "pack-cache-lru-dynamic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/pack-cache-lru-dynamic) >= 0.77.0
Provides:       crate(%{pkgname}/pack-cache-lru-dynamic) = %{version}

%description -n %{name}+pack-cache-lru-dynamic
This metapackage enables feature "pack-cache-lru-dynamic" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-static
Summary:        Interact with git repositories just like git would - feature "pack-cache-lru-static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/pack-cache-lru-static) >= 0.77.0
Provides:       crate(%{pkgname}/pack-cache-lru-static) = %{version}

%description -n %{name}+pack-cache-lru-static
This metapackage enables feature "pack-cache-lru-static" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Interact with git repositories just like git would - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/parallel) >= 0.77.0
Requires:       crate(gix-parallel-0.50/once-cell) >= 0.50.0
Requires:       crate(gix-parallel-0.50/parallel) >= 0.50.0
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+prodash
Summary:        Interact with git repositories just like git would - feature "prodash"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/default) >= 31.0.1
Requires:       crate(prodash-31/progress-tree) >= 31.0.1
Provides:       crate(%{pkgname}/prodash) = %{version}

%description -n %{name}+prodash
This metapackage enables feature "prodash" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+progress-tree
Summary:        Interact with git repositories just like git would - feature "progress-tree"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/progress-tree) >= 31.0.1
Provides:       crate(%{pkgname}/progress-tree) = %{version}

%description -n %{name}+progress-tree
This metapackage enables feature "progress-tree" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+progress-unit-bytes
Summary:        Interact with git repositories just like git would - feature "progress-unit-bytes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress-unit-bytes) >= 0.5.1
Provides:       crate(%{pkgname}/progress-unit-bytes) = %{version}

%description -n %{name}+progress-unit-bytes
This metapackage enables feature "progress-unit-bytes" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+progress-unit-human-numbers
Summary:        Interact with git repositories just like git would - feature "progress-unit-human-numbers"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.1
Requires:       crate(gix-utils-0.5/interrupt) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress-unit-human-numbers) >= 0.5.1
Provides:       crate(%{pkgname}/progress-unit-human-numbers) = %{version}

%description -n %{name}+progress-unit-human-numbers
This metapackage enables feature "progress-unit-human-numbers" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+regex
Summary:        Interact with git repositories just like git would - feature "regex"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(regex-1/std) >= 1.12.3
Provides:       crate(%{pkgname}/regex) = %{version}

%description -n %{name}+regex
This metapackage enables feature "regex" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+revision
Summary:        Interact with git repositories just like git would - feature "revision"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Requires:       crate(gix-revision-0.52/describe) >= 0.52.0
Requires:       crate(gix-revision-0.52/merge-base) >= 0.52.0
Provides:       crate(%{pkgname}/revision) = %{version}

%description -n %{name}+revision
This metapackage enables feature "revision" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+revparse-regex
Summary:        Interact with git repositories just like git would - feature "revparse-regex"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/regex) = %{version}
Requires:       crate(%{pkgname}/revision) = %{version}
Provides:       crate(%{pkgname}/revparse-regex) = %{version}

%description -n %{name}+revparse-regex
This metapackage enables feature "revparse-regex" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Interact with git repositories just like git would - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-attributes-0.37/serde) >= 0.37.1
Requires:       crate(gix-commitgraph-0.42/serde) >= 0.42.0
Requires:       crate(gix-credentials-0.42/serde) >= 0.42.1
Requires:       crate(gix-ignore-0.24/serde) >= 0.24.0
Requires:       crate(gix-index-0.58/serde) >= 0.58.0
Requires:       crate(gix-mailmap-0.36/serde) >= 0.36.1
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(gix-odb-0.87/serde) >= 0.87.0
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/serde) >= 0.77.0
Requires:       crate(gix-protocol-0.68/serde) >= 0.68.0
Requires:       crate(gix-ref-0.69/serde) >= 0.69.1
Requires:       crate(gix-revision-0.52/serde) >= 0.52.0
Requires:       crate(gix-transport-0.62/serde) >= 0.62.0
Requires:       crate(gix-url-0.40/serde) >= 0.40.1
Requires:       crate(gix-worktree-0.59/serde) >= 0.59.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Interact with git repositories just like git would - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Requires:       crate(gix-note-0.3/sha1) >= 0.3.1
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/sha1) >= 0.77.0
Requires:       crate(gix-worktree-stream-0.39/sha1) >= 0.39.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Interact with git repositories just like git would - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Requires:       crate(gix-note-0.3/sha256) >= 0.3.1
Requires:       crate(gix-object-0.66/sha256) >= 0.66.1
Requires:       crate(gix-pack-0.77/object-cache-dynamic) >= 0.77.0
Requires:       crate(gix-pack-0.77/sha256) >= 0.77.0
Requires:       crate(gix-worktree-stream-0.39/sha256) >= 0.39.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+status
Summary:        Interact with git repositories just like git would - feature "status"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blob-diff) = %{version}
Requires:       crate(%{pkgname}/dirwalk) = %{version}
Requires:       crate(%{pkgname}/gix-status) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Requires:       crate(gix-diff-0.70/index) >= 0.70.0
Provides:       crate(%{pkgname}/status) = %{version}

%description -n %{name}+status
This metapackage enables feature "status" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Interact with git repositories just like git would - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-trace-0.3/tracing) >= 0.3.1
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing-detail
Summary:        Interact with git repositories just like git would - feature "tracing-detail"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tracing) = %{version}
Requires:       crate(gix-trace-0.3/tracing-detail) >= 0.3.1
Provides:       crate(%{pkgname}/tracing-detail) = %{version}

%description -n %{name}+tracing-detail
This metapackage enables feature "tracing-detail" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tree-error
Summary:        Interact with git repositories just like git would - feature "tree-error"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/tree-error) >= 0.5.2
Provides:       crate(%{pkgname}/tree-error) = %{version}

%description -n %{name}+tree-error
This metapackage enables feature "tree-error" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-archive
Summary:        Interact with git repositories just like git would - feature "worktree-archive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/gix-archive) = %{version}
Requires:       crate(%{pkgname}/worktree-stream) = %{version}
Provides:       crate(%{pkgname}/worktree-archive) = %{version}

%description -n %{name}+worktree-archive
This metapackage enables feature "worktree-archive" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-mutation
Summary:        Interact with git repositories just like git would - feature "worktree-mutation"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/status) = %{version}
Requires:       crate(gix-worktree-0.59/add) >= 0.59.0
Requires:       crate(gix-worktree-0.59/remove) >= 0.59.0
Requires:       crate(gix-worktree-state-0.37/default) >= 0.37.0
Provides:       crate(%{pkgname}/worktree-mutation) = %{version}

%description -n %{name}+worktree-mutation
This metapackage enables feature "worktree-mutation" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-stream
Summary:        Interact with git repositories just like git would - feature "worktree-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/gix-worktree-stream) = %{version}
Requires:       crate(%{pkgname}/parallel) = %{version}
Provides:       crate(%{pkgname}/worktree-stream) = %{version}

%description -n %{name}+worktree-stream
This metapackage enables feature "worktree-stream" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zlib-sirocco
Summary:        Interact with git repositories just like git would - feature "zlib-sirocco"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-zlib-0.4/sirocco) >= 0.4.0
Provides:       crate(%{pkgname}/zlib-sirocco) = %{version}

%description -n %{name}+zlib-sirocco
This metapackage enables feature "zlib-sirocco" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
