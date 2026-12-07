# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-config
%global full_version 0.62.2
%global pkgname gix-config-0.62

Name:           rust-gix-config-0.62
Version:        0.62.2
Release:        %autorelease
Summary:        Rust crate "gix-config"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:3e11ccf82e9630c4e7befbae07cbe90e79de61dc73a34448c2dec70a13da9ebf
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-config-value-0.21/default) >= 0.21.1
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-glob-0.29/default) >= 0.29.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-ref-0.69/default) >= 0.69.1
Requires:       crate(gix-sec-0.16/default) >= 0.16.1
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-utils-0.5/bstr) >= 0.5.2
Requires:       crate(gix-utils-0.5/default) >= 0.5.2
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(unicode-bom-2/default) >= 2.0.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-config"

%package     -n %{name}+document-features
Summary:        Git-config file parser and editor from the gitoxide project - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Git-config file parser and editor from the gitoxide project - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-config-value-0.21/serde) >= 0.21.1
Requires:       crate(gix-glob-0.29/serde) >= 0.29.1
Requires:       crate(gix-ref-0.69/serde) >= 0.69.1
Requires:       crate(gix-sec-0.16/serde) >= 0.16.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Git-config file parser and editor from the gitoxide project - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.69/sha1) >= 0.69.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Git-config file parser and editor from the gitoxide project - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-ref-0.69/sha256) >= 0.69.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-config crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
