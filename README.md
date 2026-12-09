# Lynk & Co Home Assistant Custom Component


## Introduction
This custom component allows Home Assistant users to integrate and control their Lynk & Co 01 (Pre-facelift 2025) vehicles directly from Home Assistant.
It provides the functionality for multiple users to control pre climate and sensor monitoring.
A service to start and stop the engine is included as well as lock and unlock doors, and monitor various vehicle
statuses like battery level, fuel level, and climate control status, enhancing the smart home experience with vehicle management.
This has been tested on european models only.

## Table of Contents
- [Warning](#warning-warning)
- [Introduction](#introduction)
- [Installation](#installation)
  - [Prerequisites](#prerequisites)
  - [Adding the Custom Repository to HACS](#adding-the-custom-repository-to-hacs)
  - [Installing the Integration](#installing-the-integration)
- [Configuration](#configuration)
  - [Initial Setup](#initial-setup)
  - [Login Methods](#login-methods)
  - [Options Flow](#options-flow)
- [Features and Usage](#features-and-usage)
  - [Services](#services)
  - [Entities](#entities)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

## Installation

### Prerequisites
Before installing this component, make sure you have:
- Home Assistant running.
- Access to your Lynk & Co account credentials.
- Your vehicle's VIN.

### Adding the Custom Repository to HACS
1. Navigate to HACS in Home Assistant.
2. Go to "Integrations".
3. Click on the three dots in the top right corner and select "Custom repositories".
4. Enter the URL of this GitHub repository.
5. Select "Integration" in the "Category" dropdown.
6. Click "Add".

### Installing the Integration
1. Find the Lynk & Co integration in the HACS Integrations section and click "Install".
2. Restart Home Assistant.

## Configuration
Configure this integration through the Home Assistant UI.

### Initial Setup
1. Navigate to Configuration > Integrations in Home Assistant.
2. Click on "Add Integration" and search for "Lynk & Co".
3. Follow the on-screen instructions to enter your vehicle details and complete the setup.

### Login Methods
During setup you're offered two ways to log in:

- **Browser Login (recommended)** — you open a link, log in on Lynk & Co's own login page (including any CAPTCHA or 2FA), and then copy an authorization link/code back into Home Assistant. This is currently the only login method that reliably works.
- **Direct Login (legacy)** — you enter your email and password directly into Home Assistant, and the integration logs in on your behalf in the background. Lynk & Co added a CAPTCHA to this login flow, which the integration cannot solve, so this method fails for most people. It's kept around only in case it starts working again for some accounts.

**Why Browser Login needs manual copy-pasting:** normally, integrations like this redirect you straight back into Home Assistant after login, with no copy-pasting involved. That requires the vehicle manufacturer to allow Home Assistant's standard OAuth callback URL. Lynk & Co has not done this — the login flow only recognizes their own mobile app's internal link, which a browser can't open automatically, so you have to grab it by hand and paste it back in. This is a limitation on Lynk & Co's side, not something this integration can work around on its own.

I'm in contact with Lynk & Co and have asked them to allow that standard callback URL. If they do, Browser Login can become a normal one-click login with no manual copying required. There's no timeline for this, and it depends entirely on Lynk & Co — if you'd like to help move it along, a polite nudge to Lynk & Co support referencing this integration can't hurt.

### Options Flow
Options can be configured through the Options Flow in the Home Assistant UI:

1. Navigate to Configuration > Integrations.
2. Find the Lynk & Co integration and click "Configure".
3. Adjust settings such as scan interval and dark hours:
   - Configure the scan interval (in minutes) to control how frequently your vehicle's data is updated.
   - Set the start and end times for "dark hours" to limit automatic data updates during certain hours.

## Features and Usage
The device will auto-update once every other hour by default and is configurable in the options flow to update every 1-24 hours.
The system seems to be more stable with longer intervals, use force_update_data service to update when needed instead. The device will also
update itself when expecting a new state after a service has been called.

### Services
This component offers various services to interact with your vehicle, including:
- `start_climate` / `stop_climate`: Starts or stops the climate control system.
- `lock_doors` / `unlock_doors`: Locks or unlocks the doors.
- `start_flash_lights` / `stop_flash_lights`: Activates or deactivates hazard lights.
- `start_honk` / `stop_honk`: Activates or deactivates honk.
- `start_honk_flash`: Activates honk and hazard lights.
- `start_engine` / `stop_engine`: Starts or stops the engine.
- `force_update_data`: Forcing update data from the vehicle, bypassing night limit.
- `refresh_tokens`: Refreshes authentication tokens, this should not be needed, handled automatically.

#### Detailed Service Information

- **start_engine / stop_engine**: This service allows you to remotely start or stop your vehicle's engine. It's not officially supported by the Lynk & Co app.
Use with caution, as it may not always perform as expected. My observations are that the EV engine will be started and climate will be set to your latest configuration in the car.
Based on discussions in #53 it seems that this command will not work without sufficient fuel in the tank.
This has not been tested without sufficient EV battery.

### Entities
All entities are grouped under one **Lynk & Co** device per car. Highlights:

- **Lock**: lock/unlock the doors. **Device tracker**: the car's GPS position.
- **Sensors** (with proper units, so history graphs, statistics and unit conversion work): odometer, high-voltage battery, electric range, fuel level and range, fuel consumption, interior/exterior temperature, time until charged (only while charging), charger status, distance/days to service, trip meters, speed, address, alarm status.
- **Binary sensors**: each door, trunk, hood, tank flap, each window and the sunroof (open/closed); seatbelts; charger plugged in and charging; engine running; pre-climate active.
- **Problem sensors**: tyre pressure warning, bulb failure, washer fluid low, service due.
- **Diagnostic sensors**: raw status codes and "last updated" timestamps for every data group. Most are disabled by default; enable them from the device page if you need them.

For a comprehensive list of all entities, including detailed descriptions and additional sensors, please refer to [Detailed Entities Information](entities.md).

## Beta testing

New features are sometimes released as betas (versions like `1.11.0b1`) before the stable release. To get them:

1. In HACS, open the **Lynk & Co** integration.
2. Open the ⋮ menu, choose **Redownload**, and turn on **Show beta versions**.
3. Pick the beta version, download it and restart Home Assistant.

Turn the toggle off again to go back to stable releases only. Please report beta problems in the [issues](https://github.com/Donkie/Hass-Lynk-Co/issues).

## Troubleshooting

- **Direct Login fails / gets stuck**: This is expected — see [Login Methods](#login-methods). Use Browser Login instead.
- **2FA Code Issues**: Ensure the code is entered correctly and within its validity period. Generate a new code if issues persist.
- **Connection Issues**: Check that your vehicle is in an area with good cellular reception and that your Lynk & Co account is active and not facing any service disruptions.

## Contributing
Contributions are welcome! You can contribute by reporting issues, suggesting features, or submitting pull requests. Please adhere to existing coding standards and commit message guidelines.

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements
- Thanks to everyone who has contributed to this project by reporting issues, suggesting features, or submitting pull requests.
- Appreciation to the Home Assistant community for their continuous support and contributions to the ecosystem.
