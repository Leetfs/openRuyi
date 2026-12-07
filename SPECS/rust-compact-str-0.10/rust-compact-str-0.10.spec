# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name compact_str
%global full_version 0.10.0
%global pkgname compact-str-0.10

Name:           rust-compact-str-0.10
Version:        0.10.0
Release:        %autorelease
Summary:        Rust crate "compact_str"
License:        MIT
URL:            https://github.com/ParkMyCar/compact_str
#!RemoteAsset:  sha256:79fcda08c33bb58b97008b2cdada6622500e949e060f5913361763121abd2416
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(castaway-0.2/alloc) >= 0.2.3
Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(static-assertions-1/default) >= 1.0.0
Requires:       crate(zmij-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "compact_str"

%package     -n %{name}+arbitrary
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "arbitrary"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(arbitrary-1) >= 1.0.0
Provides:       crate(%{pkgname}/arbitrary) = %{version}

%description -n %{name}+arbitrary
This metapackage enables feature "arbitrary" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bevy-reflect
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "bevy-reflect"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(bevy-reflect-0.19/default) >= 0.19.0
Provides:       crate(%{pkgname}/bevy-reflect) = %{version}

%description -n %{name}+bevy-reflect
This metapackage enables feature "bevy-reflect" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+borsh
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "borsh"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(borsh-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/borsh) = %{version}

%description -n %{name}+borsh
This metapackage enables feature "borsh" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bytes
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "bytes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/bytes) = %{version}

%description -n %{name}+bytes
This metapackage enables feature "bytes" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+defmt
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "defmt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(defmt-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/defmt) = %{version}

%description -n %{name}+defmt
This metapackage enables feature "defmt" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+diesel
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "diesel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(diesel-2) >= 2.0.0
Provides:       crate(%{pkgname}/diesel) = %{version}

%description -n %{name}+diesel
This metapackage enables feature "diesel" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+garde
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "garde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(garde-0.23/derive) >= 0.23.0
Provides:       crate(%{pkgname}/garde) = %{version}

%description -n %{name}+garde
This metapackage enables feature "garde" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+markup
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "markup"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(markup-0.16) >= 0.16.0
Provides:       crate(%{pkgname}/markup) = %{version}

%description -n %{name}+markup
This metapackage enables feature "markup" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+proptest
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "proptest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(proptest-1/std) >= 1.0.0
Provides:       crate(%{pkgname}/proptest) = %{version}

%description -n %{name}+proptest
This metapackage enables feature "proptest" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pyo3
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "pyo3"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pyo3-0.29) >= 0.29.0
Provides:       crate(%{pkgname}/pyo3) = %{version}

%description -n %{name}+pyo3
This metapackage enables feature "pyo3" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+quickcheck
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "quickcheck"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(quickcheck-1) >= 1.0.0
Provides:       crate(%{pkgname}/quickcheck) = %{version}

%description -n %{name}+quickcheck
This metapackage enables feature "quickcheck" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rkyv
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "rkyv"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.8) >= 0.8.0
Provides:       crate(%{pkgname}/rkyv) = %{version}

%description -n %{name}+rkyv
This metapackage enables feature "rkyv" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+schemars
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "schemars"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(schemars-1) >= 1.0.0
Provides:       crate(%{pkgname}/schemars) = %{version}

%description -n %{name}+schemars
This metapackage enables feature "schemars" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+smallvec
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "smallvec"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(smallvec-1/default) >= 1.0.0
Requires:       crate(smallvec-1/union) >= 1.0.0
Provides:       crate(%{pkgname}/smallvec) = %{version}

%description -n %{name}+smallvec
This metapackage enables feature "smallvec" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sqlx
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "sqlx"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(sqlx-0.9) >= 0.9.0
Provides:       crate(%{pkgname}/sqlx) = %{version}

%description -n %{name}+sqlx
This metapackage enables feature "sqlx" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sqlx-mysql
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "sqlx-mysql"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/sqlx) = %{version}
Requires:       crate(sqlx-0.9/mysql) >= 0.9.0
Provides:       crate(%{pkgname}/sqlx-mysql) = %{version}

%description -n %{name}+sqlx-mysql
This metapackage enables feature "sqlx-mysql" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sqlx-postgres
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "sqlx-postgres"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/sqlx) = %{version}
Requires:       crate(sqlx-0.9/postgres) >= 0.9.0
Provides:       crate(%{pkgname}/sqlx-postgres) = %{version}

%description -n %{name}+sqlx-postgres
This metapackage enables feature "sqlx-postgres" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sqlx-sqlite
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "sqlx-sqlite"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/sqlx) = %{version}
Requires:       crate(sqlx-0.9/sqlite) >= 0.9.0
Provides:       crate(%{pkgname}/sqlx-sqlite) = %{version}

%description -n %{name}+sqlx-sqlite
This metapackage enables feature "sqlx-sqlite" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+utoipa
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "utoipa"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(utoipa-5/default) >= 5.0.0
Provides:       crate(%{pkgname}/utoipa) = %{version}

%description -n %{name}+utoipa
This metapackage enables feature "utoipa" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+valuable
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "valuable"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(valuable-0.1) >= 0.1.1
Provides:       crate(%{pkgname}/valuable) = %{version}

%description -n %{name}+valuable
This metapackage enables feature "valuable" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zeroize
Summary:        Memory efficient string type that transparently stores strings on the stack, when possible - feature "zeroize"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(zeroize-1) >= 1.0.0
Provides:       crate(%{pkgname}/zeroize) = %{version}

%description -n %{name}+zeroize
This metapackage enables feature "zeroize" for the Rust compact_str crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
