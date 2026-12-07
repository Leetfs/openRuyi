# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jiff-tzdb-platform
%global full_version 1.0.0
%global pkgname jiff-tzdb-platform-1

Name:           rust-jiff-tzdb-platform-1
Version:        1.0.0
Release:        %autorelease
Summary:        Rust crate "jiff-tzdb-platform"
License:        Unlicense OR MIT
URL:            https://github.com/BurntSushi/jiff/tree/master/crates/jiff-tzdb-platform
#!RemoteAsset:  sha256:dc65b284afcfa8f6cf189c7274c805505314a7ab975c60e1f548bff56525420e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(jiff-tzdb-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "jiff-tzdb-platform"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
