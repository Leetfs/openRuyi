# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name alias_record
%global full_version 0.3.0
%global pkgname alias-record-0.3

Name:           rust-alias-record-0.3
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "alias_record"
License:        BlueOak-1.0.0
URL:            FIXME
#!RemoteAsset:  sha256:bc537ff0e1c48739abe9c70a6208aa8805613be42fe540d67ea28860e9ce3fa3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(binrw-0.15/default) >= 0.15.1
Requires:       crate(strum-0.27/default) >= 0.27.0
Requires:       crate(strum-0.27/derive) >= 0.27.0
Requires:       crate(thiserror-2/default) >= 2.0.14
Requires:       crate(typed-builder-0.23/default) >= 0.23.2

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "alias_record"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
