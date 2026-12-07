# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name typed-builder
%global full_version 0.23.2
%global pkgname typed-builder-0.23

Name:           rust-typed-builder-0.23
Version:        0.23.2
Release:        %autorelease
Summary:        Rust crate "typed-builder"
License:        MIT OR Apache-2.0
URL:            https://github.com/idanarye/rust-typed-builder
#!RemoteAsset:  sha256:31aa81521b70f94402501d848ccc0ecaa8f93c8eb6999eb9747e72287757ffda
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(typed-builder-macro-0.23/default) >= 0.23.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "typed-builder"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
