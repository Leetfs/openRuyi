# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-path
%global full_version 0.14.2
%global pkgname gix-path-0.14

Name:           rust-gix-path-0.14
Version:        0.14.2
Release:        %autorelease
Summary:        Rust crate "gix-path"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:615e3ff75800c67022ec8065b67e0846420a88c5f484e6c4fd81c78472e4c77a
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-error-0.5/bstr) >= 0.5.3
Requires:       crate(gix-error-0.5/default) >= 0.5.3
Requires:       crate(gix-trace-0.3/default) >= 0.3.2
Requires:       crate(gix-validate-0.13/default) >= 0.13.2
Requires:       crate(winreg-0.56/default) >= 0.56.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-path"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
