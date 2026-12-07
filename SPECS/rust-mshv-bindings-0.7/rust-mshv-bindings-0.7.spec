# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name mshv-bindings
%global full_version 0.7.1
%global pkgname mshv-bindings-0.7

Name:           rust-mshv-bindings-0.7
Version:        0.7.1
Release:        %autorelease
Summary:        Rust crate "mshv-bindings"
License:        Apache-2.0 OR BSD-3-Clause
URL:            https://github.com/rust-vmm/mshv
#!RemoteAsset:  sha256:9b4b2414499597c6e31b1cd25239f19e8e8c55023b3bf8fcfa44d927cff6a123
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.39
Requires:       crate(num-enum-0.7) >= 0.7.0
Requires:       crate(vmm-sys-util-0.12/default) >= 0.12.1
Requires:       crate(zerocopy-0.8/default) >= 0.8.0
Requires:       crate(zerocopy-0.8/derive) >= 0.8.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/fam-wrappers) = %{version}

%description
Source code for takopackized Rust crate "mshv-bindings"

%package     -n %{name}+serde
Summary:        Rust FFI bindings to MSHV headers generated using Rust bindgen - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.27
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust mshv-bindings crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-derive
Summary:        Rust FFI bindings to MSHV headers generated using Rust bindgen - feature "serde_derive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-derive-1/default) >= 1.0.27
Provides:       crate(%{pkgname}/serde-derive) = %{version}

%description -n %{name}+serde-derive
This metapackage enables feature "serde_derive" for the Rust mshv-bindings crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+with-serde
Summary:        Rust FFI bindings to MSHV headers generated using Rust bindgen - feature "with-serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-derive) = %{version}
Provides:       crate(%{pkgname}/with-serde) = %{version}

%description -n %{name}+with-serde
This metapackage enables feature "with-serde" for the Rust mshv-bindings crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
