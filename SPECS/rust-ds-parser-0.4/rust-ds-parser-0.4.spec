# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ds_parser
%global full_version 0.4.0
%global pkgname ds-parser-0.4

Name:           rust-ds-parser-0.4
Version:        0.4.0
Release:        %autorelease
Summary:        Rust crate "ds_parser"
License:        BlueOak-1.0.0
URL:            https://github.com/philocalyst/ds
#!RemoteAsset:  sha256:d395f6aa836c20543332038a90f7fbd71658b9480d4e7285f99f1e950752f1f8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(alias-record-0.3/default) >= 0.3.0
Requires:       crate(binrw-0.15/default) >= 0.15.1
Requires:       crate(plist-1/default) >= 1.10.0
Requires:       crate(strum-0.28/default) >= 0.28.0
Requires:       crate(strum-0.28/derive) >= 0.28.0
Requires:       crate(thiserror-2/default) >= 2.0.14
Requires:       crate(typed-builder-0.23/default) >= 0.23.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "ds_parser"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
