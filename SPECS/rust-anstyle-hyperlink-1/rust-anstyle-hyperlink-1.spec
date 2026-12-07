# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name anstyle-hyperlink
%global full_version 1.0.3
%global pkgname anstyle-hyperlink-1

Name:           rust-anstyle-hyperlink-1
Version:        1.0.3
Release:        %autorelease
Summary:        Rust crate "anstyle-hyperlink"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-cli/anstyle.git
#!RemoteAsset:  sha256:da21405508ea80676759ddbea4f590de5533b32cfe919ef90f3cdc0448a7b63e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "anstyle-hyperlink"

%package     -n %{name}+file
Summary:        ANSI escape code hyperlinks (OSC 8) - feature "file"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(libc-0.2/default) >= 0.2.180
Requires:       crate(percent-encoding-2/default) >= 2.3.2
Provides:       crate(%{pkgname}/file) = %{version}

%description -n %{name}+file
This metapackage enables feature "file" for the Rust anstyle-hyperlink crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
