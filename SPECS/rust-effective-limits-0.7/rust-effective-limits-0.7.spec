# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name effective-limits
%global full_version 0.7.0
%global pkgname effective-limits-0.7

Name:           rust-effective-limits-0.7
Version:        0.7.0
Release:        %autorelease
Summary:        Rust crate "effective-limits"
License:        Apache-2.0
URL:            https://github.com/rbtcollins/effective-limits.rs
#!RemoteAsset:  sha256:2e3bdae5b10f5ba7648514253a2ab9fb2403479a7f6f0690af565df3577f679d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(libc-0.2/default) >= 0.2.137
Requires:       crate(sys-info-0.9/default) >= 0.9.1
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(windows-link-0.100/default) >= 0.100.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/integration-tests) = %{version}

%description
how much RAM is available for use.
Source code for takopackized Rust crate "effective-limits"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
