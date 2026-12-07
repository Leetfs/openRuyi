# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name lua-src
%global full_version 551.0.2
%global pkgname lua-src-551

Name:           rust-lua-src-551
Version:        551.0.2
Release:        %autorelease
Summary:        Rust crate "lua-src"
License:        MIT
URL:            https://github.com/mlua-rs/lua-src-rs
#!RemoteAsset:  sha256:d400ffef0e3d4d29287092bdc5a276d0bf468b2c69709d5bab0d469312d9f947
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1/default) >= 1.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/ucid) = %{version}

%description
Source code for takopackized Rust crate "lua-src"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
