# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name binrw_derive
%global full_version 0.15.2
%global pkgname binrw-derive-0.15

Name:           rust-binrw-derive-0.15
Version:        0.15.2
Release:        %autorelease
Summary:        Rust crate "binrw_derive"
License:        MIT
URL:            https://binrw.rs
#!RemoteAsset:  sha256:6df92e0e9baae4dc82c7bad7715ca40c0a5c71539057bf2ea04a5c29c980410b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(either-1/default) >= 1.0.0
Requires:       crate(proc-macro2-1/default) >= 1.0.53
Requires:       crate(proc-macro2-1/span-locations) >= 1.0.53
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/extra-traits) >= 2.0.0
Requires:       crate(syn-2/fold) >= 2.0.0
Requires:       crate(syn-2/full) >= 2.0.0
Requires:       crate(syn-2/visit) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "binrw_derive"

%package     -n %{name}+owo-colors
Summary:        Derive macro for binrw - feature "owo-colors" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(owo-colors-4/default) >= 4.0.0
Provides:       crate(%{pkgname}/owo-colors) = %{version}
Provides:       crate(%{pkgname}/verbose-backtrace) = %{version}

%description -n %{name}+owo-colors
This metapackage enables feature "owo-colors" for the Rust binrw_derive crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "verbose-backtrace" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
