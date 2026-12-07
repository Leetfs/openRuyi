# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cargo-util
%global full_version 0.2.33
%global pkgname cargo-util-0.2

Name:           rust-cargo-util-0.2
Version:        0.2.33
Release:        %autorelease
Summary:        Rust crate "cargo-util"
License:        MIT OR Apache-2.0
URL:            https://github.com/rust-lang/cargo
#!RemoteAsset:  sha256:33ab36e328ebd4ef4b7cf9a4532018012caf9facfd28426a0d5683dce92aeb46
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.102
Requires:       crate(core-foundation-0.10/default) >= 0.10.1
Requires:       crate(core-foundation-0.10/mac-os-10-7-support) >= 0.10.1
Requires:       crate(filetime-0.2/default) >= 0.2.27
Requires:       crate(hex-0.4/default) >= 0.4.3
Requires:       crate(ignore-0.4/default) >= 0.4.25
Requires:       crate(jobserver-0.1/default) >= 0.1.34
Requires:       crate(libc-0.2/default) >= 0.2.184
Requires:       crate(miow-0.6/default) >= 0.6.1
Requires:       crate(portable-atomic-1/default) >= 1.13.1
Requires:       crate(same-file-1/default) >= 1.0.6
Requires:       crate(sha2-0.11/default) >= 0.11.0
Requires:       crate(shell-escape-0.1/default) >= 0.1.5
Requires:       crate(tempfile-3/default) >= 3.27.0
Requires:       crate(tracing-0.1/std) >= 0.1.44
Requires:       crate(walkdir-2/default) >= 2.5.0
Requires:       crate(windows-sys-0.61/default) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-foundation) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-storage-filesystem) >= 0.61.0
Requires:       crate(windows-sys-0.61/win32-system-console) >= 0.61.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cargo-util"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
