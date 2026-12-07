# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sqlite-wasm-rs
%global full_version 0.5.1
%global pkgname sqlite-wasm-rs-0.5

Name:           rust-sqlite-wasm-rs-0.5
Version:        0.5.1
Release:        %autorelease
Summary:        Rust crate "sqlite-wasm-rs"
License:        MIT
URL:            https://github.com/Spxg/sqlite-wasm-rs
#!RemoteAsset:  sha256:05e98301bf8b0540c7de45ecd760539b9c62f5772aed172f08efba597c11cd5d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cc-1) >= 1.2.27
Requires:       crate(hashbrown-0.16/default-hasher) >= 0.16.1
Requires:       crate(js-sys-0.3) >= 0.3.81
Requires:       crate(thiserror-2) >= 2.0.12
Requires:       crate(wasm-bindgen-0.2) >= 0.2.104

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/sqlite3mc) = %{version}

%description
Source code for takopackized Rust crate "sqlite-wasm-rs"

%package     -n %{name}+bindgen
Summary:        `wasm32-unknown-unknown` bindings to the libsqlite3 library - feature "bindgen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bindgen-0.72/default) >= 0.72.0
Provides:       crate(%{pkgname}/bindgen) = %{version}

%description -n %{name}+bindgen
This metapackage enables feature "bindgen" for the Rust sqlite-wasm-rs crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
