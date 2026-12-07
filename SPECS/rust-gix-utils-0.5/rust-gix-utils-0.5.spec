# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-utils
%global full_version 0.5.3
%global pkgname gix-utils-0.5

Name:           rust-gix-utils-0.5
Version:        0.5.3
Release:        %autorelease
Summary:        Rust crate "gix-utils"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:b5e6d46894c7a4fd9c5e26d233a0fa836002ba0af9a11aef58923d317c486e10
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fastrand-2) >= 2.4.1
Requires:       crate(getrandom-0.4/default) >= 0.4.0
Requires:       crate(unicode-normalization-0.1) >= 0.1.19

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/cache-efficiency-debug) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-utils"

%package     -n %{name}+bstr
Summary:        Utilities shared by the gitoxide crates - feature "bstr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/std) >= 1.12.0
Provides:       crate(%{pkgname}/bstr) = %{version}

%description -n %{name}+bstr
This metapackage enables feature "bstr" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        Utilities shared by the gitoxide crates - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+interrupt
Summary:        Utilities shared by the gitoxide crates - feature "interrupt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-error-0.5/default) >= 0.5.3
Provides:       crate(%{pkgname}/interrupt) = %{version}

%description -n %{name}+interrupt
This metapackage enables feature "interrupt" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+io-pipe
Summary:        Utilities shared by the gitoxide crates - feature "io-pipe"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytes-1/default) >= 1.11.1
Provides:       crate(%{pkgname}/io-pipe) = %{version}

%description -n %{name}+io-pipe
This metapackage enables feature "io-pipe" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+prodash
Summary:        Utilities shared by the gitoxide crates - feature "prodash" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/default) >= 31.0.1
Provides:       crate(%{pkgname}/prodash) = %{version}
Provides:       crate(%{pkgname}/progress) = %{version}

%description -n %{name}+prodash
This metapackage enables feature "prodash" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "progress" feature.

%package     -n %{name}+progress-unit-bytes
Summary:        Utilities shared by the gitoxide crates - feature "progress-unit-bytes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytesize-2/default) >= 2.3.1
Requires:       crate(prodash-31/unit-bytes) >= 31.0.1
Provides:       crate(%{pkgname}/progress-unit-bytes) = %{version}

%description -n %{name}+progress-unit-bytes
This metapackage enables feature "progress-unit-bytes" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+progress-unit-human-numbers
Summary:        Utilities shared by the gitoxide crates - feature "progress-unit-human-numbers"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(prodash-31/unit-human) >= 31.0.1
Provides:       crate(%{pkgname}/progress-unit-human-numbers) = %{version}

%description -n %{name}+progress-unit-human-numbers
This metapackage enables feature "progress-unit-human-numbers" for the Rust gix-utils crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
