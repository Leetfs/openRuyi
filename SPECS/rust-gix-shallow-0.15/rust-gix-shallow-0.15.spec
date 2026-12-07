# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-shallow
%global full_version 0.15.1
%global pkgname gix-shallow-0.15

Name:           rust-gix-shallow-0.15
Version:        0.15.1
Release:        %autorelease
Summary:        Rust crate "gix-shallow"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:1d805949578724b5164c90ec6d19567832ccaa5ba8a3fe26f7befc52007e2407
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-lock-26/default) >= 26.0.0
Requires:       crate(nonempty-0.12/default) >= 0.12.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-shallow"

%package     -n %{name}+serde
Summary:        Handle files specifying the shallow boundary - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(nonempty-0.12/serialize) >= 0.12.0
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(serde-1/std) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-shallow crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Handle files specifying the shallow boundary - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-shallow crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Handle files specifying the shallow boundary - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-shallow crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
