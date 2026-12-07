# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name opener
%global full_version 0.9.0
%global pkgname opener-0.9

Name:           rust-opener-0.9
Version:        0.9.0
Release:        %autorelease
Summary:        Rust crate "opener"
License:        MIT OR Apache-2.0
URL:            https://github.com/Seeker14491/opener
#!RemoteAsset:  sha256:c826edd923022c3907477383fc77708fa68807170754fe7be1fd3496c57a1f1c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(normpath-1/default) >= 1.0.0
Requires:       crate(url-2/default) >= 2.0.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-com) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-ui-shell) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-ui-windowsandmessaging) >= 0.61.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "opener"

%package     -n %{name}+reveal
Summary:        Open a file or link using the system default program - feature "reveal"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-com) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-ui-shell) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-ui-shell-common) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-ui-windowsandmessaging) >= 0.61.0
Requires:       crate(zbus-5/default) >= 5.0.0
Requires:       crate(zbus-5/url) >= 5.0.0
Provides:       crate(%{pkgname}/reveal) = %{version}

%description -n %{name}+reveal
This metapackage enables feature "reveal" for the Rust opener crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
