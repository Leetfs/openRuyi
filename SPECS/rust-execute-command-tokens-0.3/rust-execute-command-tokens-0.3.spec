# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name execute-command-tokens
%global full_version 0.3.0
%global pkgname execute-command-tokens-0.3

Name:           rust-execute-command-tokens-0.3
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "execute-command-tokens"
License:        MIT
URL:            https://magiclen.org/execute
#!RemoteAsset:  sha256:9ef469ea74199a1c75f76f5176e18e4a8864caa6b7ca528c97a5f5fe67c94902
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "execute-command-tokens"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
