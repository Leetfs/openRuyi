# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-imara-diff
%global full_version 0.3.4
%global pkgname gix-imara-diff-0.3

Name:           rust-gix-imara-diff-0.3
Version:        0.3.4
Release:        %autorelease
Summary:        Rust crate "gix-imara-diff"
License:        Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:23347fa4a29a440eebf045d0bc21da465c0dc70434c2a4bcdfcc658f16c9e27e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(hashbrown-0.15/default-hasher) >= 0.15.0
Requires:       crate(hashbrown-0.15/inline-more) >= 0.15.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unified-diff) = %{version}

%description
Source code for takopackized Rust crate "gix-imara-diff"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
