# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo-util-terminal
%global full_version 0.1.3
%global pkgname cargo-util-terminal-0.1

Name:           rust-cargo-util-terminal-0.1
Version:        0.1.3
Release:        %autorelease
Summary:        Rust crate "cargo-util-terminal"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/cargo
#!RemoteAsset:  sha256:2f9e4b9b1629251f42ca7774d39a94486e575bf6629cfc20d5e99a04663fb7bd
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(annotate-snippets-0.12/default) >= 0.12.15
Requires:       crate(annotate-snippets-0.12/simd) >= 0.12.15
Requires:       crate(anstream-1/default) >= 1.0.0
Requires:       crate(anstyle-1/default) >= 1.0.14
Requires:       crate(anstyle-hyperlink-1/default) >= 1.0.2
Requires:       crate(anstyle-hyperlink-1/file) >= 1.0.2
Requires:       crate(anstyle-progress-0.1/default) >= 0.1.0
Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(cargo-util-0.2/default) >= 0.2.33
Requires:       crate(libc-0.2/default) >= 0.2.184
Requires:       crate(serde-1/default) >= 1.0.228
Requires:       crate(serde-1/derive) >= 1.0.228
Requires:       crate(serde-json-1/default) >= 1.0.149
Requires:       crate(serde-json-1/raw-value) >= 1.0.149
Requires:       crate(supports-hyperlinks-3/default) >= 3.2.0
Requires:       crate(supports-unicode-3/default) >= 3.0.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-security) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-console) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-io) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-jobobjects) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-threading) >= 0.61.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cargo-util-terminal"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
