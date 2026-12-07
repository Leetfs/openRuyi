# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name parking_lot
%global full_version 0.13.0
%global pkgname parking-lot-0.13

Name:           rust-parking-lot-0.13
Version:        0.13.0
Release:        %autorelease
Summary:        Rust crate "parking_lot"
License:        MIT OR Apache-2.0
URL:            https://github.com/Amanieu/parking_lot
#!RemoteAsset:  sha256:a9cf937ca4e1d0b7578784559063422fc39ae7c5a00f02471f2614d5486fd226
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(lock-api-0.5/default) >= 0.5.0
Requires:       crate(parking-lot-core-0.10/default) >= 0.10.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/send-guard) = %{version}

%description
Source code for takopackized Rust crate "parking_lot"

%package     -n %{name}+arc-lock
Summary:        More compact and efficient implementations of the standard synchronization primitives - feature "arc_lock"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lock-api-0.5/arc-lock) >= 0.5.0
Provides:       crate(%{pkgname}/arc-lock) = %{version}

%description -n %{name}+arc-lock
This metapackage enables feature "arc_lock" for the Rust parking_lot crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+deadlock-detection
Summary:        More compact and efficient implementations of the standard synchronization primitives - feature "deadlock_detection"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(parking-lot-core-0.10/deadlock-detection) >= 0.10.0
Provides:       crate(%{pkgname}/deadlock-detection) = %{version}

%description -n %{name}+deadlock-detection
This metapackage enables feature "deadlock_detection" for the Rust parking_lot crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+nightly
Summary:        More compact and efficient implementations of the standard synchronization primitives - feature "nightly"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(parking-lot-core-0.10/nightly) >= 0.10.0
Provides:       crate(%{pkgname}/nightly) = %{version}

%description -n %{name}+nightly
This metapackage enables feature "nightly" for the Rust parking_lot crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+owning-ref
Summary:        More compact and efficient implementations of the standard synchronization primitives - feature "owning_ref"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lock-api-0.5/owning-ref) >= 0.5.0
Provides:       crate(%{pkgname}/owning-ref) = %{version}

%description -n %{name}+owning-ref
This metapackage enables feature "owning_ref" for the Rust parking_lot crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        More compact and efficient implementations of the standard synchronization primitives - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(lock-api-0.5/serde) >= 0.5.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust parking_lot crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
