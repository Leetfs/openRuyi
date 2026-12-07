# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name human_format
%global full_version 1.2.1
%global pkgname human-format-1

Name:           rust-human-format-1
Version:        1.2.1
Release:        %autorelease
Summary:        Rust crate "human_format"
License:        MIT
URL:            https://bobgneu.github.io/human-format-rs/
#!RemoteAsset:  sha256:eaec953f16e5bcf6b8a3cb3aa959b17e5577dbd2693e94554c462c08be22624b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/panic-parse) = %{version}

%description
Source code for takopackized Rust crate "human_format"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
