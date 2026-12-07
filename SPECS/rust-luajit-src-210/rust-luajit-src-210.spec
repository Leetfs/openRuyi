# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name luajit-src
%global full_version 210.7.5+63c8f1a
%global pkgname luajit-src-210

Name:           rust-luajit-src-210
Version:        210.7.5
Release:        %autorelease
Summary:        Rust crate "luajit-src"
License:        MIT
URL:            https://github.com/mlua-rs/luajit-src-rs
#!RemoteAsset:  sha256:a98fb6f037124098f4c2283286a0431a4bb0b1d243b90ca1a4d34dd268ea5b96
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1/default) >= 1.2.0
Requires:       crate(which-8/default) >= 8.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "luajit-src"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
