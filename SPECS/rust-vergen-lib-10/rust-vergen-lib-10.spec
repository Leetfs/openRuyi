# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name vergen-lib
%global full_version 10.0.1
%global pkgname vergen-lib-10

Name:           rust-vergen-lib-10
Version:        10.0.1
Release:        %autorelease
Summary:        Rust crate "vergen-lib"
License:        MIT OR Apache-2.0
URL:            https://github.com/rustyhorde/vergen
#!RemoteAsset:  sha256:8cd42fd155c2c2971f6d00face12ec245fbb604fce011ccaf2306d014c2e97ca
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(bon-3/default) >= 3.9.3
Requires:       crate(rustversion-1) >= 1.0.22

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/build) = %{version}
Provides:       crate(%{pkgname}/cargo) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/emit-and-set) = %{version}
Provides:       crate(%{pkgname}/git) = %{version}
Provides:       crate(%{pkgname}/rustc) = %{version}
Provides:       crate(%{pkgname}/si) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "vergen-lib"

%package     -n %{name}+vcs-info
Summary:        Common code used to support the vergen libraries - feature "vcs_info"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.150
Provides:       crate(%{pkgname}/vcs-info) = %{version}

%description -n %{name}+vcs-info
This metapackage enables feature "vcs_info" for the Rust vergen-lib crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
