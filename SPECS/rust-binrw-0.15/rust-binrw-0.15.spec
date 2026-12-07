# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name binrw
%global full_version 0.15.2
%global pkgname binrw-0.15

Name:           rust-binrw-0.15
Version:        0.15.2
Release:        %autorelease
Summary:        Rust crate "binrw"
License:        MIT
URL:            https://binrw.rs
#!RemoteAsset:  sha256:6ad120d555272286c1017d25165ab8bd74806f13fc85b258484ec7e4ce75458f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(array-init-2/default) >= 2.0.0
Requires:       crate(binrw-derive-0.15/default) >= 0.15.2
Requires:       crate(bytemuck-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "binrw"

%package     -n %{name}+default
Summary:        Helping read structs from binary data using ✨macro magic✨ - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}/verbose-backtrace) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust binrw crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+verbose-backtrace
Summary:        Helping read structs from binary data using ✨macro magic✨ - feature "verbose-backtrace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(binrw-derive-0.15/verbose-backtrace) >= 0.15.2
Provides:       crate(%{pkgname}/verbose-backtrace) = %{version}

%description -n %{name}+verbose-backtrace
This metapackage enables feature "verbose-backtrace" for the Rust binrw crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
