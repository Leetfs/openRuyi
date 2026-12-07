# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-diff
%global full_version 0.70.0
%global pkgname gix-diff-0.70

Name:           rust-gix-diff-0.70
Version:        0.70.0
Release:        %autorelease
Summary:        Rust crate "gix-diff"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:2c794988335792f85c3ca79c385c950b3a921a71ba3df361cb1f9e5b6bd4a6e4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-object-0.66/default) >= 0.66.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "gix-diff"

%package     -n %{name}+blob
Summary:        Calculate differences between various git objects - feature "blob"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-imara-diff-0.3/default) >= 0.3.2
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-tempfile-26/default) >= 26.0.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-traverse-0.64/default) >= 0.64.0
Requires:       crate(gix-worktree-0.59/attributes) >= 0.59.0
Provides:       crate(%{pkgname}/blob) = %{version}

%description -n %{name}+blob
This metapackage enables feature "blob" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Calculate differences between various git objects - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/blob) = %{version}
Requires:       crate(%{pkgname}/index) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Calculate differences between various git objects - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+index
Summary:        Calculate differences between various git objects - feature "index"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-attributes-0.37/default) >= 0.37.1
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-pathspec-0.22/default) >= 0.22.1
Provides:       crate(%{pkgname}/index) = %{version}

%description -n %{name}+index
This metapackage enables feature "index" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Calculate differences between various git objects - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-index-0.58/serde) >= 0.58.0
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Calculate differences between various git objects - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Calculate differences between various git objects - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wasm
Summary:        Calculate differences between various git objects - feature "wasm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(getrandom-0.4/wasm-js) >= 0.4.0
Provides:       crate(%{pkgname}/wasm) = %{version}

%description -n %{name}+wasm
This metapackage enables feature "wasm" for the Rust gix-diff crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
