# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name crates-io
%global full_version 0.41.3
%global pkgname crates-io-0.41

Name:           rust-crates-io-0.41
Version:        0.41.3
Release:        %autorelease
Summary:        Rust crate "crates-io"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/cargo
#!RemoteAsset:  sha256:54c254dab5d7e143a186ed2797d71c2c5a8f54ed0f492c9b33b4eb49208248cb
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(http-1/default) >= 1.4.0
Requires:       crate(percent-encoding-2/default) >= 2.3.2
Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-1/derive) >= 1.0.228
Requires:       crate(serde-json-1/default) >= 1.0.149
Requires:       crate(thiserror-2/default) >= 2.0.18
Requires:       crate(url-2/default) >= 2.5.8

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "crates-io"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
