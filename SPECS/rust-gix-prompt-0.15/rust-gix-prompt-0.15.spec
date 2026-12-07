# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-prompt
%global full_version 0.15.1
%global pkgname gix-prompt-0.15

Name:           rust-gix-prompt-0.15
Version:        0.15.1
Release:        %autorelease
Summary:        Rust crate "gix-prompt"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:3ee604d7746080ae7e1023bf47204bcc2c5f307bfbe2306a3c90b1bfd1a2c6d8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-command-0.9/default) >= 0.9.1
Requires:       crate(gix-config-value-0.18/default) >= 0.18.1
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(rustix-1/default) >= 1.1.2
Requires:       crate(rustix-1/termios) >= 1.1.2
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-prompt"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
