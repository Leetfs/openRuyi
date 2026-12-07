# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name dua-core
%global full_version 4.2.0
%global pkgname dua-core-4

Name:           rust-dua-core-4
Version:        4.2.0
Release:        %autorelease
Summary:        Rust crate "dua-core"
License:        MIT
URL:            https://github.com/Byron/dua-cli
#!RemoteAsset:  sha256:d687862f3206e7c660daeb6ab0200c65e58fccd7e508819e4bd9949304c640a8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(crossbeam-0.8/default) >= 0.8.0
Requires:       crate(libc-0.2/default) >= 0.2.186
Requires:       crate(windows-sys-0.61/default) >= 0.61.1
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.1
Requires:       crate(windows-sys-0.61/win32-security) >= 0.61.1
Requires:       crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "dua-core"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
