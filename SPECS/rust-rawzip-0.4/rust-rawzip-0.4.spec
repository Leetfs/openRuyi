# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rawzip
%global full_version 0.4.4
%global pkgname rawzip-0.4

Name:           rust-rawzip-0.4
Version:        0.4.4
Release:        %autorelease
Summary:        Rust crate "rawzip"
License:        MIT
URL:            https://github.com/nickbabcock/rawzip
#!RemoteAsset:  sha256:9d9575f44c8cf85bc843ad666dcdf20d05a7753772bef56eb2a5140282b32150
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rawzip"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
