# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jiff-static
%global full_version 1.1.0
%global pkgname jiff-static-1

Name:           rust-jiff-static-1
Version:        1.1.0
Release:        %autorelease
Summary:        Rust crate "jiff-static"
License:        Unlicense OR MIT
URL:            https://github.com/BurntSushi/jiff/tree/master/crates/jiff-static
#!RemoteAsset:  sha256:27b729c549d3efb5855b3c80b0ee8ee1850d56330a127382fe2760965741c1f3
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(jiff-core-1/default) >= 1.1.0
Requires:       crate(proc-macro2-1/default) >= 1.0.93
Requires:       crate(quote-1/default) >= 1.0.38
Requires:       crate(syn-3/default) >= 3.0.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/perf-inline) = %{version}
Provides:       crate(%{pkgname}/tz-fat) = %{version}

%description
Source code for takopackized Rust crate "jiff-static"

%package     -n %{name}+tzdb
Summary:        Create static TimeZone values for Jiff (useful in core-only environments) - feature "tzdb"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jiff-tzdb-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/tzdb) = %{version}

%description -n %{name}+tzdb
This metapackage enables feature "tzdb" for the Rust jiff-static crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
