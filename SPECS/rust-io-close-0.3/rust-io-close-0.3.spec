# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name io-close
%global full_version 0.3.7
%global pkgname io-close-0.3

Name:           rust-io-close-0.3
Version:        0.3.7
Release:        %autorelease
Summary:        Rust crate "io-close"
License:        MIT OR Apache-2.0
URL:            https://gitlab.com/wufz/io-close
#!RemoteAsset:  sha256:9cadcf447f06744f8ce713d2d6239bb5bde2c357a452397a9ed90c625da390bc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.80
Requires:       crate(winapi-0.3/default) >= 0.3.9
Requires:       crate(winapi-0.3/handleapi) >= 0.3.9
Requires:       crate(winapi-0.3/std) >= 0.3.9
Requires:       crate(winapi-0.3/winsock2) >= 0.3.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "io-close"

%package     -n %{name}+os-pipe
Summary:        Extension trait for safely dropping I/O writers such as File and BufWriter - feature "os_pipe"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(os-pipe-0.9/default) >= 0.9.2
Provides:       crate(%{pkgname}/os-pipe) = %{version}

%description -n %{name}+os-pipe
This metapackage enables feature "os_pipe" for the Rust io-close crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
