# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ntest
%global full_version 0.10.0
%global pkgname ntest-0.10

Name:           rust-ntest-0.10
Version:        0.10.0
Release:        %autorelease
Summary:        Rust crate "ntest"
License:        MIT
URL:            https://github.com/becheran/ntest
#!RemoteAsset:  sha256:7fddcec96a55ae9a8fbb2c84224eaef0e2172fad4f57e45c60f15948299e24a2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ntest-test-cases-0.10/default) >= 0.10.0
Requires:       crate(ntest-timeout-0.10/default) >= 0.10.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "ntest"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
