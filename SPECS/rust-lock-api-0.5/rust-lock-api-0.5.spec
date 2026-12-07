# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name lock_api
%global full_version 0.5.0
%global pkgname lock-api-0.5

Name:           rust-lock-api-0.5
Version:        0.5.0
Release:        %autorelease
Summary:        Rust crate "lock_api"
License:        MIT OR Apache-2.0
URL:            https://github.com/Amanieu/parking_lot
#!RemoteAsset:  sha256:65d91b22da179613dcf4d6ec8349563f52a363f6849e03b00dd0a185ec4a59af
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(scopeguard-1) >= 1.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/arc-lock) = %{version}
Provides:       crate(%{pkgname}/atomic-usize) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Compatible with no_std.
Source code for takopackized Rust crate "lock_api"

%package     -n %{name}+owning-ref
Summary:        Wrappers to create fully-featured Mutex and RwLock types - feature "owning_ref"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(owning-ref-0.4/default) >= 0.4.1
Provides:       crate(%{pkgname}/owning-ref) = %{version}

%description -n %{name}+owning-ref
Compatible with no_std.
This metapackage enables feature "owning_ref" for the Rust lock_api crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Wrappers to create fully-featured Mutex and RwLock types - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1) >= 1.0.229
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
Compatible with no_std.
This metapackage enables feature "serde" for the Rust lock_api crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
