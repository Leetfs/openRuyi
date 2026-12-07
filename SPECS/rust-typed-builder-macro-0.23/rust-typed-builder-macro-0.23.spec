# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name typed-builder-macro
%global full_version 0.23.2
%global pkgname typed-builder-macro-0.23

Name:           rust-typed-builder-macro-0.23
Version:        0.23.2
Release:        %autorelease
Summary:        Rust crate "typed-builder-macro"
License:        MIT OR Apache-2.0
URL:            https://github.com/idanarye/rust-typed-builder
#!RemoteAsset:  sha256:076a02dc54dd46795c2e9c8282ed40bcfb1e22747e955de9389a1de28190fb26
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/extra-traits) >= 2.0.0
Requires:       crate(syn-2/full) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "typed-builder-macro"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
