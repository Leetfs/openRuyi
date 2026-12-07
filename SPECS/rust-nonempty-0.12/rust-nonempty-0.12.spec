# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name nonempty
%global full_version 0.12.0
%global pkgname nonempty-0.12

Name:           rust-nonempty-0.12
Version:        0.12.0
Release:        %autorelease
Summary:        Rust crate "nonempty"
License:        MIT
URL:            https://github.com/cloudhead/nonempty
#!RemoteAsset:  sha256:9737e026353e5cd0736f98eddae28665118eb6f6600902a7f50db585621fecb6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "nonempty"

%package     -n %{name}+arbitrary
Summary:        Correct by construction non-empty vector - feature "arbitrary"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arbitrary-1/default) >= 1.0.0
Requires:       crate(arbitrary-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/arbitrary) = %{version}

%description -n %{name}+arbitrary
This metapackage enables feature "arbitrary" for the Rust nonempty crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bincode
Summary:        Correct by construction non-empty vector - feature "bincode"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bincode-2/default) >= 2.0.1
Provides:       crate(%{pkgname}/bincode) = %{version}

%description -n %{name}+bincode
This metapackage enables feature "bincode" for the Rust nonempty crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serialize
Summary:        Correct by construction non-empty vector - feature "serialize"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/serialize) = %{version}

%description -n %{name}+serialize
This metapackage enables feature "serialize" for the Rust nonempty crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
