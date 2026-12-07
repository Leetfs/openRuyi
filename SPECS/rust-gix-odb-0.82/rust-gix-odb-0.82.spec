# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-odb
%global full_version 0.82.0
%global pkgname gix-odb-0.82

Name:           rust-gix-odb-0.82
Version:        0.82.0
Release:        %autorelease
Summary:        Rust crate "gix-odb"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:7fadc59f6fa0f9dd445eceee61060a2b59ca557f48da9fc677f567db535b782a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(arc-swap-1/default) >= 1.9.0
Requires:       crate(gix-features-0.48/crc32) >= 0.48.1
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/walkdir) >= 0.48.1
Requires:       crate(gix-features-0.48/zlib) >= 0.48.1
Requires:       crate(gix-fs-0.21/default) >= 0.21.2
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Requires:       crate(gix-object-0.62/default) >= 0.62.0
Requires:       crate(gix-pack-0.72) >= 0.72.0
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(gix-quote-0.7/default) >= 0.7.2
Requires:       crate(memmap2-0.9/default) >= 0.9.10
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(tempfile-3/default) >= 3.26.0
Requires:       crate(thiserror-2/default) >= 2.0.18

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

%package     -n %{name}+parallel
Summary:        Implements various git object databases - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-features-0.48/crc32) >= 0.48.1
Requires:       crate(gix-features-0.48/parallel) >= 0.48.1
Requires:       crate(gix-features-0.48/walkdir) >= 0.48.1
Requires:       crate(gix-features-0.48/zlib) >= 0.48.1
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Implements various git object databases - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(gix-object-0.62/serde) >= 0.62.0
Requires:       crate(gix-pack-0.72/serde) >= 0.72.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Implements various git object databases - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Requires:       crate(gix-pack-0.72/sha1) >= 0.72.0
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Implements various git object databases - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Requires:       crate(gix-pack-0.72/sha256) >= 0.72.0
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-odb crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
