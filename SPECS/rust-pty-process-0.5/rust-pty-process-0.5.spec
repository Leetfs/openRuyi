# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name pty-process
%global full_version 0.5.3
%global pkgname pty-process-0.5

Name:           rust-pty-process-0.5
Version:        0.5.3
Release:        %autorelease
Summary:        Rust crate "pty-process"
License:        MIT
URL:            https://git.tozt.net/pty-process
#!RemoteAsset:  sha256:71cec9e2670207c5ebb9e477763c74436af3b9091dd550b9fb3c1bec7f3ea266
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(rustix-1/default) >= 1.0.7
Requires:       crate(rustix-1/fs) >= 1.0.7
Requires:       crate(rustix-1/process) >= 1.0.7
Requires:       crate(rustix-1/pty) >= 1.0.7
Requires:       crate(rustix-1/termios) >= 1.0.7

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "pty-process"

%package     -n %{name}+tokio
Summary:        Spawn commands attached to a pty - feature "tokio" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.46.1
Requires:       crate(tokio-1/fs) >= 1.46.1
Requires:       crate(tokio-1/net) >= 1.46.1
Requires:       crate(tokio-1/process) >= 1.46.1
Provides:       crate(%{pkgname}/async) = %{version}
Provides:       crate(%{pkgname}/tokio) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust pty-process crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "async" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
