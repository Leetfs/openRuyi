# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name execute-command-macro-impl
%global full_version 0.3.1
%global pkgname execute-command-macro-impl-0.3

Name:           rust-execute-command-macro-impl-0.3
Version:        0.3.1
Release:        %autorelease
Summary:        Rust crate "execute-command-macro-impl"
License:        MIT
URL:            https://magiclen.org/execute
#!RemoteAsset:  sha256:b8c5a27e7bee282720b3706db28e922a368d4b4d8302ad1d459ad2dbd7d61a77
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(execute-command-tokens-0.3/default) >= 0.3.0
Requires:       crate(quote-1/default) >= 1.0.35
Requires:       crate(syn-3/parsing) >= 3.0.0
Requires:       crate(syn-3/proc-macro) >= 3.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "execute-command-macro-impl"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
