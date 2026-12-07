# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo-credential-libsecret
%global full_version 0.5.11
%global pkgname cargo-credential-libsecret-0.5

Name:           rust-cargo-credential-libsecret-0.5
Version:        0.5.11
Release:        %autorelease
Summary:        Rust crate "cargo-credential-libsecret"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/cargo
#!RemoteAsset:  sha256:8db81e53925d0c8b7d1728fc884518d35e0b292873ef4c52447a3e807fade873
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(cargo-credential-0.4/default) >= 0.4.11
Requires:       crate(libloading-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cargo-credential-libsecret"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
