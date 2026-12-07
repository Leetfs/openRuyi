# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ppmd-rust
%global full_version 1.5.2
%global pkgname ppmd-rust-1

Name:           rust-ppmd-rust-1
Version:        1.5.2
Release:        %autorelease
Summary:        Rust crate "ppmd-rust"
License:        CC0-1.0 OR MIT-0
URL:            https://github.com/hasenbanck/ppmd-rust
#!RemoteAsset:  sha256:cd4acc8d264ea385db64ccfdcdfd5909ee9eda0975666723d59f3bfec80b3611
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unstable-tagged-offsets) = %{version}

%description
Source code for takopackized Rust crate "ppmd-rust"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
