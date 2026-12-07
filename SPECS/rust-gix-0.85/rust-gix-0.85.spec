# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix
%global full_version 0.85.0
%global pkgname gix-0.85

Name:           rust-gix-0.85
Version:        0.85.0
Release:        %autorelease
Summary:        Rust crate "gix"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:fa8b2e38ebfc4484dfef8580ddcaf8abb7285e6f3eb6413ff6775d104ae96ca6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-actor-0.41/default) >= 0.41.1
Requires:       crate(gix-commitgraph-0.37/default) >= 0.37.1
Requires:       crate(gix-config-0.58/default) >= 0.58.0
Requires:       crate(gix-date-0.15/default) >= 0.15.5
Requires:       crate(gix-diff-0.65) >= 0.65.0
Requires:       crate(gix-discover-0.53/default) >= 0.53.0
Requires:       crate(gix-error-0.2/default) >= 0.2.4
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-glob-0.26/default) >= 0.26.1
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Requires:       crate(gix-lock-23/default) >= 23.0.0
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-odb-0.82/default) >= 0.82.0
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-protocol-0.63/default) >= 0.63.0
Requires:       crate(gix-ref-0.65/default) >= 0.65.0
Requires:       crate(gix-refspec-0.43/default) >= 0.43.0
Requires:       crate(gix-revision-0.47) >= 0.47.0
Requires:       crate(gix-revwalk-0.33/default) >= 0.33.0
Requires:       crate(gix-sec-0.14/default) >= 0.14.1
Requires:       crate(gix-shallow-0.12/default) >= 0.12.1
Requires:       crate(gix-tempfile-23) >= 23.0.0
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(gix-traverse-0.59/default) >= 0.59.0
Requires:       crate(gix-url-0.36/default) >= 0.36.1
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(gix-validate-0.11/default) >= 0.11.2
Requires:       crate(nonempty-0.12/default) >= 0.12.0
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/tree-editor) = %{version}

%description
Source code for takopackized Rust crate "gix"

%package     -n %{name}+async-network-client
Summary:        Interact with git repositories just like git would - feature "async-network-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/credentials) = %{version}
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/streaming-input) >= 0.72.0
Requires:       crate(gix-protocol-0.63/async-client) >= 0.63.0
Requires:       crate(gix-transport-0.57/default) >= 0.57.2
Provides:       crate(%{pkgname}/async-network-client) = %{version}

%description -n %{name}+async-network-client
This metapackage enables feature "async-network-client" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-network-client-async-std
Summary:        Interact with git repositories just like git would - feature "async-network-client-async-std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-network-client) = %{version}
Requires:       crate(%{pkgname}/async-std) = %{version}
Requires:       crate(gix-transport-0.57/async-std) >= 0.57.2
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
Requires:       crate(gix-attributes-0.33/default) >= 0.33.2
Requires:       crate(gix-filter-0.32/default) >= 0.32.0
Requires:       crate(gix-pathspec-0.18/default) >= 0.18.1
Requires:       crate(gix-submodule-0.32/default) >= 0.32.0
Requires:       crate(gix-worktree-0.54/attributes) >= 0.54.0
Provides:       crate(%{pkgname}/attributes) = %{version}

%description -n %{name}+attributes
This metapackage enables feature "attributes" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+auto-chain-error
Summary:        Interact with git repositories just like git would - feature "auto-chain-error"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.2/auto-chain-error) >= 0.2.4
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
Requires:       crate(gix-blame-0.15/default) >= 0.15.0
Provides:       crate(%{pkgname}/blame) = %{version}

%description -n %{name}+blame
This metapackage enables feature "blame" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blob-diff
Summary:        Interact with git repositories just like git would - feature "blob-diff"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(gix-diff-0.65/blob) >= 0.65.0
Provides:       crate(%{pkgname}/blob-diff) = %{version}

%description -n %{name}+blob-diff
This metapackage enables feature "blob-diff" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-network-client) = %{version}
Requires:       crate(gix-transport-0.57/http-client-curl) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}

%description -n %{name}+blocking-http-transport-curl
This metapackage enables feature "blocking-http-transport-curl" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl-openssl
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl-openssl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}
Requires:       crate(gix-transport-0.57/http-client-curl-openssl) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-curl-openssl) = %{version}

%description -n %{name}+blocking-http-transport-curl-openssl
This metapackage enables feature "blocking-http-transport-curl-openssl" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-curl-rustls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-curl-rustls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-curl) = %{version}
Requires:       crate(gix-transport-0.57/http-client-curl-rust-tls) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-curl-rustls) = %{version}

%description -n %{name}+blocking-http-transport-curl-rustls
This metapackage enables feature "blocking-http-transport-curl-rustls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-network-client) = %{version}
Requires:       crate(gix-transport-0.57/http-client-reqwest) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}

%description -n %{name}+blocking-http-transport-reqwest
This metapackage enables feature "blocking-http-transport-reqwest" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-native-tls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-native-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.57/http-client-reqwest-native-tls) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-native-tls) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-native-tls
This metapackage enables feature "blocking-http-transport-reqwest-native-tls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-rust-tls
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-rust-tls"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.57/http-client-reqwest-rust-tls) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-rust-tls) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-rust-tls
This metapackage enables feature "blocking-http-transport-reqwest-rust-tls" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-http-transport-reqwest-rust-tls-trust-dns
Summary:        Interact with git repositories just like git would - feature "blocking-http-transport-reqwest-rust-tls-trust-dns"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blocking-http-transport-reqwest) = %{version}
Requires:       crate(gix-transport-0.57/http-client-reqwest-rust-tls-trust-dns) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-http-transport-reqwest-rust-tls-trust-dns) = %{version}

%description -n %{name}+blocking-http-transport-reqwest-rust-tls-trust-dns
This metapackage enables feature "blocking-http-transport-reqwest-rust-tls-trust-dns" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-network-client
Summary:        Interact with git repositories just like git would - feature "blocking-network-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/credentials) = %{version}
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/streaming-input) >= 0.72.0
Requires:       crate(gix-protocol-0.63/blocking-client) >= 0.63.0
Requires:       crate(gix-transport-0.57/default) >= 0.57.2
Provides:       crate(%{pkgname}/blocking-network-client) = %{version}

%description -n %{name}+blocking-network-client
This metapackage enables feature "blocking-network-client" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cache-efficiency-debug
Summary:        Interact with git repositories just like git would - feature "cache-efficiency-debug"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/cache-efficiency-debug) >= 0.48.1
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Provides:       crate(%{pkgname}/cache-efficiency-debug) = %{version}

%description -n %{name}+cache-efficiency-debug
This metapackage enables feature "cache-efficiency-debug" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+comfort
Summary:        Interact with git repositories just like git would - feature "comfort"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/progress-unit-bytes) >= 0.48.1
Requires:       crate(gix-features-0.48/progress-unit-human-numbers) >= 0.48.1
Provides:       crate(%{pkgname}/comfort) = %{version}

%description -n %{name}+comfort
This metapackage enables feature "comfort" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+command
Summary:        Interact with git repositories just like git would - feature "command"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-command-0.9/default) >= 0.9.1
Provides:       crate(%{pkgname}/command) = %{version}

%description -n %{name}+command
This metapackage enables feature "command" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+credentials
Summary:        Interact with git repositories just like git would - feature "credentials"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-credentials-0.38/default) >= 0.38.1
Requires:       crate(gix-negotiate-0.33/default) >= 0.33.0
Requires:       crate(gix-prompt-0.15/default) >= 0.15.1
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
Requires:       crate(%{pkgname}/max-performance-safe) = %{version}
Requires:       crate(%{pkgname}/sha1) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+dirwalk
Summary:        Interact with git repositories just like git would - feature "dirwalk"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/excludes) = %{version}
Requires:       crate(gix-dir-0.27/default) >= 0.27.0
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

%package     -n %{name}+excludes
Summary:        Interact with git repositories just like git would - feature "excludes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Requires:       crate(gix-ignore-0.21/default) >= 0.21.1
Requires:       crate(gix-worktree-0.54) >= 0.54.0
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
Requires:       crate(gix-archive-0.34) >= 0.34.0
Provides:       crate(%{pkgname}/gix-archive) = %{version}

%description -n %{name}+gix-archive
This metapackage enables feature "gix-archive" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-status
Summary:        Interact with git repositories just like git would - feature "gix-status"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-status-0.32/default) >= 0.32.0
Requires:       crate(gix-status-0.32/worktree-rewrites) >= 0.32.0
Provides:       crate(%{pkgname}/gix-status) = %{version}

%description -n %{name}+gix-status
This metapackage enables feature "gix-status" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+gix-worktree-stream
Summary:        Interact with git repositories just like git would - feature "gix-worktree-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-worktree-stream-0.34/default) >= 0.34.0
Provides:       crate(%{pkgname}/gix-worktree-stream) = %{version}

%description -n %{name}+gix-worktree-stream
This metapackage enables feature "gix-worktree-stream" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+hp-tempfile-registry
Summary:        Interact with git repositories just like git would - feature "hp-tempfile-registry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-tempfile-23/hp-hashmap) >= 23.0.0
Provides:       crate(%{pkgname}/hp-tempfile-registry) = %{version}

%description -n %{name}+hp-tempfile-registry
This metapackage enables feature "hp-tempfile-registry" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+index
Summary:        Interact with git repositories just like git would - feature "index"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-index-0.53/default) >= 0.53.0
Provides:       crate(%{pkgname}/index) = %{version}

%description -n %{name}+index
This metapackage enables feature "index" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+interrupt
Summary:        Interact with git repositories just like git would - feature "interrupt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-tempfile-23/signals) >= 23.0.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(signal-hook-0.4) >= 0.4.3
Provides:       crate(%{pkgname}/interrupt) = %{version}

%description -n %{name}+interrupt
This metapackage enables feature "interrupt" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+mailmap
Summary:        Interact with git repositories just like git would - feature "mailmap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/revision) = %{version}
Requires:       crate(gix-mailmap-0.33/default) >= 0.33.1
Provides:       crate(%{pkgname}/mailmap) = %{version}

%description -n %{name}+mailmap
This metapackage enables feature "mailmap" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+max-control
Summary:        Interact with git repositories just like git would - feature "max-control" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/pack-cache-lru-dynamic) = %{version}
Requires:       crate(%{pkgname}/pack-cache-lru-static) = %{version}
Requires:       crate(%{pkgname}/parallel) = %{version}
Provides:       crate(%{pkgname}/max-control) = %{version}
Provides:       crate(%{pkgname}/max-performance) = %{version}
Provides:       crate(%{pkgname}/max-performance-safe) = %{version}

%description -n %{name}+max-control
This metapackage enables feature "max-control" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "max-performance", and "max-performance-safe" features.

%package     -n %{name}+merge
Summary:        Interact with git repositories just like git would - feature "merge"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/blob-diff) = %{version}
Requires:       crate(%{pkgname}/tree-editor) = %{version}
Requires:       crate(gix-merge-0.18) >= 0.18.0
Provides:       crate(%{pkgname}/merge) = %{version}

%description -n %{name}+merge
This metapackage enables feature "merge" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+need-more-recent-msrv
Summary:        Interact with git repositories just like git would - feature "need-more-recent-msrv"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/merge) = %{version}
Requires:       crate(%{pkgname}/tree-editor) = %{version}
Provides:       crate(%{pkgname}/need-more-recent-msrv) = %{version}

%description -n %{name}+need-more-recent-msrv
This metapackage enables feature "need-more-recent-msrv" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-dynamic
Summary:        Interact with git repositories just like git would - feature "pack-cache-lru-dynamic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/pack-cache-lru-dynamic) >= 0.72.0
Provides:       crate(%{pkgname}/pack-cache-lru-dynamic) = %{version}

%description -n %{name}+pack-cache-lru-dynamic
This metapackage enables feature "pack-cache-lru-dynamic" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-static
Summary:        Interact with git repositories just like git would - feature "pack-cache-lru-static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/pack-cache-lru-static) >= 0.72.0
Provides:       crate(%{pkgname}/pack-cache-lru-static) = %{version}

%description -n %{name}+pack-cache-lru-static
This metapackage enables feature "pack-cache-lru-static" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Interact with git repositories just like git would - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+prodash
Summary:        Interact with git repositories just like git would - feature "prodash"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/default) >= 31.0.0
Requires:       crate(prodash-31/progress-tree) >= 31.0.0
Provides:       crate(%{pkgname}/prodash) = %{version}

%description -n %{name}+prodash
This metapackage enables feature "prodash" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+progress-tree
Summary:        Interact with git repositories just like git would - feature "progress-tree"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/progress-tree) >= 31.0.0
Provides:       crate(%{pkgname}/progress-tree) = %{version}

%description -n %{name}+progress-tree
This metapackage enables feature "progress-tree" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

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
Requires:       crate(gix-revision-0.47/describe) >= 0.47.0
Requires:       crate(gix-revision-0.47/merge-base) >= 0.47.0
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
Requires:       crate(gix-attributes-0.33/serde) >= 0.33.2
Requires:       crate(gix-commitgraph-0.37/serde) >= 0.37.1
Requires:       crate(gix-credentials-0.38/serde) >= 0.38.1
Requires:       crate(gix-ignore-0.21/serde) >= 0.21.1
Requires:       crate(gix-index-0.53/serde) >= 0.53.0
Requires:       crate(gix-mailmap-0.33/serde) >= 0.33.1
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(gix-odb-0.82/serde) >= 0.82.0
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/serde) >= 0.72.0
Requires:       crate(gix-protocol-0.63/serde) >= 0.63.0
Requires:       crate(gix-ref-0.65/serde) >= 0.65.0
Requires:       crate(gix-revision-0.47/serde) >= 0.47.0
Requires:       crate(gix-transport-0.57/serde) >= 0.57.2
Requires:       crate(gix-url-0.36/serde) >= 0.36.1
Requires:       crate(gix-worktree-0.54/serde) >= 0.54.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Interact with git repositories just like git would - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/sha1) >= 0.72.0
Requires:       crate(gix-worktree-stream-0.34/sha1) >= 0.34.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Interact with git repositories just like git would - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Requires:       crate(gix-pack-0.72/object-cache-dynamic) >= 0.72.0
Requires:       crate(gix-pack-0.72/sha256) >= 0.72.0
Requires:       crate(gix-worktree-stream-0.34/sha256) >= 0.34.0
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
Requires:       crate(gix-diff-0.65/index) >= 0.65.0
Provides:       crate(%{pkgname}/status) = %{version}

%description -n %{name}+status
This metapackage enables feature "status" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Interact with git repositories just like git would - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/tracing) >= 0.48.1
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing-detail
Summary:        Interact with git repositories just like git would - feature "tracing-detail"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tracing) = %{version}
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/tracing-detail) >= 0.48.1
Provides:       crate(%{pkgname}/tracing-detail) = %{version}

%description -n %{name}+tracing-detail
This metapackage enables feature "tracing-detail" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tree-error
Summary:        Interact with git repositories just like git would - feature "tree-error"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.2/tree-error) >= 0.2.4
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
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(gix-worktree-state-0.32/default) >= 0.32.0
Provides:       crate(%{pkgname}/worktree-mutation) = %{version}

%description -n %{name}+worktree-mutation
This metapackage enables feature "worktree-mutation" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+worktree-stream
Summary:        Interact with git repositories just like git would - feature "worktree-stream"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/attributes) = %{version}
Requires:       crate(%{pkgname}/gix-worktree-stream) = %{version}
Provides:       crate(%{pkgname}/worktree-stream) = %{version}

%description -n %{name}+worktree-stream
This metapackage enables feature "worktree-stream" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zlib-ng
Summary:        Interact with git repositories just like git would - feature "zlib-ng" and 3 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/once-cell) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/zlib) >= 0.48.1
Provides:       crate(%{pkgname}/zlib-ng) = %{version}
Provides:       crate(%{pkgname}/zlib-ng-compat) = %{version}
Provides:       crate(%{pkgname}/zlib-rs) = %{version}
Provides:       crate(%{pkgname}/zlib-stock) = %{version}

%description -n %{name}+zlib-ng
This metapackage enables feature "zlib-ng" for the Rust gix crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "zlib-ng-compat", "zlib-rs", and "zlib-stock" features.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
