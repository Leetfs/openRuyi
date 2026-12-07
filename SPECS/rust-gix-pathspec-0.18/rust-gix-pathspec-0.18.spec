# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-pathspec
%global full_version 0.18.1
%global pkgname gix-pathspec-0.18

Name:           rust-gix-pathspec-0.18
Version:        0.18.1
Release:        %autorelease
Summary:        Rust crate "gix-pathspec"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:3050783b41ee11511e1e8fb35623df81806194f4030395f14f48ea37c2798c9f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bitflags-2/default) >= 2.0.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-attributes-0.33/default) >= 0.33.1
Requires:       crate(gix-config-value-0.18/default) >= 0.18.1
Requires:       crate(gix-glob-0.26/default) >= 0.26.1
Requires:       crate(gix-path-0.12/default) >= 0.12.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-pathspec"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
