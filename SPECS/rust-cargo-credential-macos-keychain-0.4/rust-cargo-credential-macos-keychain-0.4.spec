# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo-credential-macos-keychain
%global full_version 0.4.26
%global pkgname cargo-credential-macos-keychain-0.4

Name:           rust-cargo-credential-macos-keychain-0.4
Version:        0.4.26
Release:        %autorelease
Summary:        Rust crate "cargo-credential-macos-keychain"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/cargo
#!RemoteAsset:  sha256:daf279a812ba09450e150152a6cfdff65431a7b8692ea90167e30fd03a35ba70
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cargo-credential-0.4/default) >= 0.4.11
Requires:       crate(security-framework-3/default) >= 3.7.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cargo-credential-macos-keychain"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
