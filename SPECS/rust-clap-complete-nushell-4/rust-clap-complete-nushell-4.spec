# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name clap_complete_nushell
%global full_version 4.6.3
%global pkgname clap-complete-nushell-4

Name:           rust-clap-complete-nushell-4
Version:        4.6.3
Release:        %autorelease
Summary:        Rust crate "clap_complete_nushell"
License:        MIT OR Apache-2.0
URL:            https://github.com/clap-rs/clap
#!RemoteAsset:  sha256:2572c7b66e6c875ce4f4b57b852a3238e3f6dadd209798c714d9408a4f892131
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(clap-4/std) >= 4.6.6
Requires:       crate(clap-complete-4/default) >= 4.5.51

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "clap_complete_nushell"

%package     -n %{name}+unstable-shell-tests
Summary:        Generator library used with clap for Nushell completion scripts - feature "unstable-shell-tests"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(completest-1/default) >= 1.1.0
Requires:       crate(completest-nu-1/default) >= 1.1.0
Provides:       crate(%{pkgname}/unstable-shell-tests) = %{version}

%description -n %{name}+unstable-shell-tests
This metapackage enables feature "unstable-shell-tests" for the Rust clap_complete_nushell crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
