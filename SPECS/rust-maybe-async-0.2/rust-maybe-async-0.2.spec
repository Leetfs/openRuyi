# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name maybe-async
%global full_version 0.2.11
%global pkgname maybe-async-0.2

Name:           rust-maybe-async-0.2
Version:        0.2.11
Release:        %autorelease
Summary:        Rust crate "maybe-async"
License:        MIT
URL:            https://github.com/fMeow/maybe-async-rs
#!RemoteAsset:  sha256:746873a384ad60adc5db74471dfaba74bd278afbdcfd81db93fafcdfc8b5ca0c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/full) >= 2.0.0
Requires:       crate(syn-2/visit-mut) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/is-sync) = %{version}

%description
Source code for takopackized Rust crate "maybe-async"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
