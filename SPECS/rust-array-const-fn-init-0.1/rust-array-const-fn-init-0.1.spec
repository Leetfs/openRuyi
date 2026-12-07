# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name array-const-fn-init
%global full_version 0.1.1
%global pkgname array-const-fn-init-0.1

Name:           rust-array-const-fn-init-0.1
Version:        0.1.1
Release:        %autorelease
Summary:        Rust crate "array-const-fn-init"
License:        MIT OR Apache-2.0
URL:            https://github.com/haraldh/array-const-fn-init
#!RemoteAsset:  sha256:8bcb85e548c05d407fa6faff46b750ba287714ef32afc0f5e15b4641ffd6affb
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "array-const-fn-init"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
