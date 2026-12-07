# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-object
%global full_version 0.62.0
%global pkgname gix-object-0.62

Name:           rust-gix-object-0.62
Version:        0.62.0
Release:        %autorelease
Summary:        Rust crate "gix-object"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:019b38afc3eac1e41f9fe09a327664b313ba4a120fa5f40e3678795d0e42783e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(gix-actor-0.41/default) >= 0.41.1
Requires:       crate(gix-date-0.15/default) >= 0.15.5
Requires:       crate(gix-features-0.48/default) >= 0.48.1
Requires:       crate(gix-features-0.48/progress) >= 0.48.1
Requires:       crate(gix-hash-0.25/default) >= 0.25.1
Requires:       crate(gix-hashtable-0.15/default) >= 0.15.2
Requires:       crate(gix-utils-0.3/default) >= 0.3.3
Requires:       crate(gix-validate-0.11/default) >= 0.11.2
Requires:       crate(itoa-1/default) >= 1.0.17
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(smallvec-1/write) >= 1.15.1
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-object"

%package     -n %{name}+document-features
Summary:        Immutable and mutable git objects with decoding and encoding support - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-object crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Immutable and mutable git objects with decoding and encoding support - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(gix-actor-0.41/serde) >= 0.41.1
Requires:       crate(gix-hash-0.25/serde) >= 0.25.1
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(smallvec-1/serde) >= 1.15.1
Requires:       crate(smallvec-1/write) >= 1.15.1
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-object crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Immutable and mutable git objects with decoding and encoding support - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha1) >= 0.25.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-object crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Immutable and mutable git objects with decoding and encoding support - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.25/sha256) >= 0.25.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-object crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
