# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-parallel
%global full_version 0.50.2
%global pkgname gix-parallel-0.50

Name:           rust-gix-parallel-0.50
Version:        0.50.2
Release:        %autorelease
Summary:        Rust crate "gix-parallel"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:d3a5c86eeec0194a3444611b4762ba05cc5029408a617348b4f6a74a34c222cd
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-trace-0.3/default) >= 0.3.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-parallel"

%package     -n %{name}+document-features
Summary:        Serial and parallel computation helpers and shared ownership primitives for gitoxide - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-parallel crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+once-cell
Summary:        Serial and parallel computation helpers and shared ownership primitives for gitoxide - feature "once_cell"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(once-cell-1/default) >= 1.21.3
Provides:       crate(%{pkgname}/once-cell) = %{version}

%description -n %{name}+once-cell
This metapackage enables feature "once_cell" for the Rust gix-parallel crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallel
Summary:        Serial and parallel computation helpers and shared ownership primitives for gitoxide - feature "parallel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(crossbeam-channel-0.5/default) >= 0.5.15
Requires:       crate(parking-lot-0.13) >= 0.13.0
Provides:       crate(%{pkgname}/parallel) = %{version}

%description -n %{name}+parallel
This metapackage enables feature "parallel" for the Rust gix-parallel crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
