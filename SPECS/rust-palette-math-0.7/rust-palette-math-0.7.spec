# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name palette_math
%global full_version 0.7.7
%global pkgname palette-math-0.7

Name:           rust-palette-math-0.7
Version:        0.7.7
Release:        %autorelease
Summary:        Rust crate "palette_math"
License:        MIT OR Apache-2.0
URL:            https://github.com/Ogeon/palette
#!RemoteAsset:  sha256:6e6eb142958d64335fb0e345c5b9ead2ecd6fc438c307e9d7d3c4fd428dbaf12
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "palette_math"

%package     -n %{name}+libm
Summary:        Low level color math behind the more high level `palette` crate - feature "libm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libm-0.2) >= 0.2.1
Provides:       crate(%{pkgname}/libm) = %{version}

%description -n %{name}+libm
This metapackage enables feature "libm" for the Rust palette_math crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wide
Summary:        Low level color math behind the more high level `palette` crate - feature "wide"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wide-0.7) >= 0.7.3
Provides:       crate(%{pkgname}/wide) = %{version}

%description -n %{name}+wide
This metapackage enables feature "wide" for the Rust palette_math crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
