# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-prompt
%global full_version 0.19.1
%global pkgname gix-prompt-0.19

Name:           rust-gix-prompt-0.19
Version:        0.19.1
Release:        %autorelease
Summary:        Rust crate "gix-prompt"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:4d9650eedebb85e55577831db217403333416573356de722a040415c416f1cec
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-config-value-0.21/default) >= 0.21.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(parking-lot-0.12/default) >= 0.12.4
Requires:       crate(rustix-1/default) >= 1.1.2
Requires:       crate(rustix-1/termios) >= 1.1.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-prompt"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
