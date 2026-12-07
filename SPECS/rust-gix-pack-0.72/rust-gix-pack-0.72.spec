# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-pack
%global full_version 0.72.0
%global pkgname gix-pack-0.72

Name:           rust-gix-pack-0.72
Version:        0.72.0
Release:        %autorelease
Summary:        Rust crate "gix-pack"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:ca3e7f1726cd2c0cd1cf1fc20be8a8e623f0b163f1f8d6fc836cfb9bc8cd758b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-chunk-0.7/default) >= 0.7.2
Requires:       crate(gix-error-0.2/default) >= 0.2.4
Requires:       crate(gix-features-0.48/crc32) >= 0.48.1
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/zlib) >= 0.48.1
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(memmap2-0.9/default) >= 0.9.10
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-pack"

%package     -n %{name}+default
Summary:        Implements git packs and related data structures - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/generate) = %{version}
Requires:       crate(%{pkgname}/streaming-input) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Implements git packs and related data structures - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+generate
Summary:        Implements git packs and related data structures - feature "generate"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-diff-0.65) >= 0.65.0
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Requires:       crate(gix-traverse-0.59/default) >= 0.59.0
Requires:       crate(parking-lot-0.12) >= 0.12.4
Provides:       crate(%{pkgname}/generate) = %{version}

%description -n %{name}+generate
This metapackage enables feature "generate" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+object-cache-dynamic
Summary:        Implements git packs and related data structures - feature "object-cache-dynamic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(clru-0.6/default) >= 0.6.1
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Provides:       crate(%{pkgname}/object-cache-dynamic) = %{version}

%description -n %{name}+object-cache-dynamic
This metapackage enables feature "object-cache-dynamic" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-dynamic
Summary:        Implements git packs and related data structures - feature "pack-cache-lru-dynamic"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(clru-0.6/default) >= 0.6.1
Provides:       crate(%{pkgname}/pack-cache-lru-dynamic) = %{version}

%description -n %{name}+pack-cache-lru-dynamic
This metapackage enables feature "pack-cache-lru-dynamic" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pack-cache-lru-static
Summary:        Implements git packs and related data structures - feature "pack-cache-lru-static"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(uluru-3/default) >= 3.0.0
Provides:       crate(%{pkgname}/pack-cache-lru-static) = %{version}

%description -n %{name}+pack-cache-lru-static
This metapackage enables feature "pack-cache-lru-static" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Implements git packs and related data structures - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/crc32) >= 0.48.1
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-features-0.48/zlib) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Implements git packs and related data structures - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Implements git packs and related data structures - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Implements git packs and related data structures - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+streaming-input
Summary:        Implements git packs and related data structures - feature "streaming-input"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-tempfile-23) >= 23.0.0
Requires:       crate(parking-lot-0.12) >= 0.12.4
Provides:       crate(%{pkgname}/streaming-input) = %{version}

%description -n %{name}+streaming-input
This metapackage enables feature "streaming-input" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wasm
Summary:        Implements git packs and related data structures - feature "wasm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-diff-0.65/wasm) >= 0.65.0
Provides:       crate(%{pkgname}/wasm) = %{version}

%description -n %{name}+wasm
This metapackage enables feature "wasm" for the Rust gix-pack crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
