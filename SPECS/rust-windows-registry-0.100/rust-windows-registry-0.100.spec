# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name windows-registry
%global full_version 0.100.0
%global pkgname windows-registry-0.100

Name:           rust-windows-registry-0.100
Version:        0.100.0
Release:        %autorelease
Summary:        Rust crate "windows-registry"
License:        MIT OR Apache-2.0
URL:            https://github.com/microsoft/windows-rs
#!RemoteAsset:  sha256:a14b75dbbc0f2bb1ebbf6dcb6dc0035ae17f10ec280045d10fa27ad8874903b2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(windows-link-0.100) >= 0.100.0
Requires:       crate(windows-result-0.100) >= 0.100.0
Requires:       crate(windows-strings-0.100) >= 0.100.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "windows-registry"

%package     -n %{name}+std
Summary:        Windows registry - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-result-0.100/std) >= 0.100.0
Requires:       crate(windows-strings-0.100/std) >= 0.100.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust windows-registry crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
