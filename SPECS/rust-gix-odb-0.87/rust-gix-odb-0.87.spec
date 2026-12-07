# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-odb
%global full_version 0.87.0
%global pkgname gix-odb-0.87

Name:           rust-gix-odb-0.87
Version:        0.87.0
Release:        %autorelease
Summary:        Rust crate "gix-odb"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:941b5b99fed282a5b05b54ea486c36c76b558afe151e6804c3acdd5c8f3c3459
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(arc-swap-1/default) >= 1.9.0
Requires:       crate(crc32fast-1/default) >= 1.5.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-fs-0.24/walkdir) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-hashtable-0.18/default) >= 0.18.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-pack-0.77) >= 0.77.0
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-quote-0.10/default) >= 0.10.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(gix-zlib-0.4/default) >= 0.4.0
Requires:       crate(memmap2-0.9/default) >= 0.9.11
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(tempfile-3/default) >= 3.26.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-odb"

%package     -n %{name}+document-features
Summary:        Implements various git object databases - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Implements various git object databases - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(gix-pack-0.77/serde) >= 0.77.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Implements various git object databases - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Requires:       crate(gix-pack-0.77/sha1) >= 0.77.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Implements various git object databases - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Requires:       crate(gix-pack-0.77/sha256) >= 0.77.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
