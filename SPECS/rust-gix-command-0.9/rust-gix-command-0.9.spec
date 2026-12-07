# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-command
%global full_version 0.9.2
%global pkgname gix-command-0.9

Name:           rust-gix-command-0.9
Version:        0.9.2
Release:        %autorelease
Summary:        Rust crate "gix-command"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:cf4363accdf6ef7ba861871d2d521ab7418a04aaaed919fadb022af71d379b12
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(gix-path-0.12/default) >= 0.12.4
Requires:       crate(gix-quote-0.7/default) >= 0.7.2
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(shell-words-1/default) >= 1.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-command"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
