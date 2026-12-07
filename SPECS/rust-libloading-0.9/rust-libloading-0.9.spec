# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name libloading
%global full_version 0.9.1
%global pkgname libloading-0.9

Name:           rust-libloading-0.9
Version:        0.9.1
Release:        %autorelease
Summary:        Rust crate "libloading"
License:        ISC
URL:            https://github.com/nagisa/rust_libloading/
#!RemoteAsset:  sha256:a1832accd5a4ca2795ace4d05d15c4039be15b62d3b950eff99746a990e3cc10
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(windows-link-0.2/default) >= 0.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "libloading"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
