# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-trace
%global full_version 0.3.2
%global pkgname gix-trace-0.3

Name:           rust-gix-trace-0.3
Version:        0.3.2
Release:        %autorelease
Summary:        Rust crate "gix-trace"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:1c96f84d731a96780e6a7ad5ee70b4ecc398499946b62617945fbaeb6ab878f8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/tracing-detail) = %{version}

%description
Source code for takopackized Rust crate "gix-trace"

%package     -n %{name}+document-features
Summary:        Provide minimal `tracing` support that can be turned off to zero cost - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-trace crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+forest
Summary:        Provide minimal `tracing` support that can be turned off to zero cost - feature "forest"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/tracing) = %{version}
Requires:       crate(gix-error-0.5/default) >= 0.5.3
Requires:       crate(smallvec-1/default) >= 1.15.1
Requires:       crate(smallvec-1/write) >= 1.15.1
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.22
Provides:       crate(%{pkgname}/forest) = %{version}

%description -n %{name}+forest
This metapackage enables feature "forest" for the Rust gix-trace crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+forest-ansi
Summary:        Provide minimal `tracing` support that can be turned off to zero cost - feature "forest-ansi"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/forest) = %{version}
Requires:       crate(nu-ansi-term-0.50/default) >= 0.50.3
Provides:       crate(%{pkgname}/forest-ansi) = %{version}

%description -n %{name}+forest-ansi
This metapackage enables feature "forest-ansi" for the Rust gix-trace crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+forest-cpu-time
Summary:        Provide minimal `tracing` support that can be turned off to zero cost - feature "forest-cpu-time"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/forest) = %{version}
Requires:       crate(libc-0.2) >= 0.2.186
Provides:       crate(%{pkgname}/forest-cpu-time) = %{version}

%description -n %{name}+forest-cpu-time
This metapackage enables feature "forest-cpu-time" for the Rust gix-trace crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+tracing
Summary:        Provide minimal `tracing` support that can be turned off to zero cost - feature "tracing"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tracing-0.1/std) >= 0.1.44
Provides:       crate(%{pkgname}/tracing) = %{version}

%description -n %{name}+tracing
This metapackage enables feature "tracing" for the Rust gix-trace crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
