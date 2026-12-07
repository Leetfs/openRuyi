# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name execute-command-macro
%global full_version 0.3.0
%global pkgname execute-command-macro-0.3

Name:           rust-execute-command-macro-0.3
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "execute-command-macro"
License:        MIT
URL:            https://magiclen.org/execute
#!RemoteAsset:  sha256:889365b82d31077b07ed81c1b37f49eed80266f57c99bc3706e8d8d4783388ac
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(execute-command-macro-impl-0.3/default) >= 0.3.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "execute-command-macro"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
