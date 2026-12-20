import datetime

from tesla_protocol.command import common_pb2 as _common_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tesla_protocol.command import keys_pb2 as _keys_pb2
from tesla_protocol.command import signatures_pb2 as _signatures_pb2
from tesla_protocol.command import vcsec_pb2 as _vcsec_pb2
from tesla_protocol.command import vehicle_pb2 as _vehicle_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OperationStatus_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OPERATIONSTATUS_OK: _ClassVar[OperationStatus_E]
    OPERATIONSTATUS_ERROR: _ClassVar[OperationStatus_E]

class VehicleDataFields(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTHING: _ClassVar[VehicleDataFields]
    gui_settings: _ClassVar[VehicleDataFields]
    charge_state: _ClassVar[VehicleDataFields]
    climate_state: _ClassVar[VehicleDataFields]
    drive_state: _ClassVar[VehicleDataFields]
    vehicle_state: _ClassVar[VehicleDataFields]
    vehicle_config: _ClassVar[VehicleDataFields]
    location_state: _ClassVar[VehicleDataFields]
    closures_state: _ClassVar[VehicleDataFields]
    parked_accessory_state: _ClassVar[VehicleDataFields]
    charge_schedule_state: _ClassVar[VehicleDataFields]
    preconditioning_schedule_state: _ClassVar[VehicleDataFields]
    media_state: _ClassVar[VehicleDataFields]
    media_detail_state: _ClassVar[VehicleDataFields]
    tire_pressure_state: _ClassVar[VehicleDataFields]
    vehicle_detail_state: _ClassVar[VehicleDataFields]
    software_update_state: _ClassVar[VehicleDataFields]
    parental_controls_state: _ClassVar[VehicleDataFields]
    alert_state: _ClassVar[VehicleDataFields]
    light_show_state: _ClassVar[VehicleDataFields]
    vehicle_image_state: _ClassVar[VehicleDataFields]
    soh_state: _ClassVar[VehicleDataFields]
    suspension_state: _ClassVar[VehicleDataFields]
    child_presence_detection_state: _ClassVar[VehicleDataFields]
    media_now_playing_state: _ClassVar[VehicleDataFields]
    media_playback_progress: _ClassVar[VehicleDataFields]
    media_volume_state: _ClassVar[VehicleDataFields]
    media_authorization_state: _ClassVar[VehicleDataFields]
    display_state: _ClassVar[VehicleDataFields]
    media_login_state: _ClassVar[VehicleDataFields]
    keep_on_accessory_ports_state: _ClassVar[VehicleDataFields]
    arcade_state: _ClassVar[VehicleDataFields]
    mobile_app_notify_state: _ClassVar[VehicleDataFields]
    legacy_vehicle_state_media_info: _ClassVar[VehicleDataFields]

class RemoteNavTripOrder_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RemoteNavTripOrderReplace: _ClassVar[RemoteNavTripOrder_E]
    RemoteNavTripOrderPrepend: _ClassVar[RemoteNavTripOrder_E]
    RemoteNavTripOrderAppend: _ClassVar[RemoteNavTripOrder_E]

class GamepadConnectStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GAMEPAD_CONNECT_UNSPECIFIED: _ClassVar[GamepadConnectStatus]
    GAMEPAD_CONNECT_CONNECTED: _ClassVar[GamepadConnectStatus]
    GAMEPAD_CONNECT_TOO_MANY_PLAYERS: _ClassVar[GamepadConnectStatus]
    GAMEPAD_CONNECT_DISCONNECTED: _ClassVar[GamepadConnectStatus]
    GAMEPAD_CONNECT_FAILED: _ClassVar[GamepadConnectStatus]

class AppKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    APP_KIND_UNSPECIFIED: _ClassVar[AppKind]
    APP_KIND_GAME: _ClassVar[AppKind]
    APP_KIND_THEATER: _ClassVar[AppKind]

class AppControl(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    APP_CONTROL_UNSPECIFIED: _ClassVar[AppControl]
    APP_CONTROL_TOUCH: _ClassVar[AppControl]
    APP_CONTROL_CONTROLLER: _ClassVar[AppControl]
    APP_CONTROL_STEERING: _ClassVar[AppControl]

class AppInstallState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    APP_INSTALL_STATE_UNSPECIFIED: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_BUILTIN: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_INSTALLED: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_NOT_INSTALLED: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_FAILED: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_DOWNLOADING: _ClassVar[AppInstallState]
    APP_INSTALL_STATE_INSTALL_REQUESTED: _ClassVar[AppInstallState]

class MediaType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MEDIA_TYPE_UNKNOWN: _ClassVar[MediaType]
    MEDIA_TYPE_SONG: _ClassVar[MediaType]
    MEDIA_TYPE_ALBUM: _ClassVar[MediaType]
    MEDIA_TYPE_PLAYLIST: _ClassVar[MediaType]
    MEDIA_TYPE_ARTIST: _ClassVar[MediaType]
    MEDIA_TYPE_PODCAST: _ClassVar[MediaType]
    MEDIA_TYPE_EPISODE: _ClassVar[MediaType]
    MEDIA_TYPE_STATION: _ClassVar[MediaType]
    MEDIA_TYPE_KARAOKE: _ClassVar[MediaType]
    MEDIA_TYPE_CHANNEL: _ClassVar[MediaType]
    MEDIA_TYPE_RADIO: _ClassVar[MediaType]
    MEDIA_TYPE_AUDIOBOOK: _ClassVar[MediaType]
    MEDIA_TYPE_SPORT: _ClassVar[MediaType]
    MEDIA_TYPE_COLLECTION: _ClassVar[MediaType]
OPERATIONSTATUS_OK: OperationStatus_E
OPERATIONSTATUS_ERROR: OperationStatus_E
NOTHING: VehicleDataFields
gui_settings: VehicleDataFields
charge_state: VehicleDataFields
climate_state: VehicleDataFields
drive_state: VehicleDataFields
vehicle_state: VehicleDataFields
vehicle_config: VehicleDataFields
location_state: VehicleDataFields
closures_state: VehicleDataFields
parked_accessory_state: VehicleDataFields
charge_schedule_state: VehicleDataFields
preconditioning_schedule_state: VehicleDataFields
media_state: VehicleDataFields
media_detail_state: VehicleDataFields
tire_pressure_state: VehicleDataFields
vehicle_detail_state: VehicleDataFields
software_update_state: VehicleDataFields
parental_controls_state: VehicleDataFields
alert_state: VehicleDataFields
light_show_state: VehicleDataFields
vehicle_image_state: VehicleDataFields
soh_state: VehicleDataFields
suspension_state: VehicleDataFields
child_presence_detection_state: VehicleDataFields
media_now_playing_state: VehicleDataFields
media_playback_progress: VehicleDataFields
media_volume_state: VehicleDataFields
media_authorization_state: VehicleDataFields
display_state: VehicleDataFields
media_login_state: VehicleDataFields
keep_on_accessory_ports_state: VehicleDataFields
arcade_state: VehicleDataFields
mobile_app_notify_state: VehicleDataFields
legacy_vehicle_state_media_info: VehicleDataFields
RemoteNavTripOrderReplace: RemoteNavTripOrder_E
RemoteNavTripOrderPrepend: RemoteNavTripOrder_E
RemoteNavTripOrderAppend: RemoteNavTripOrder_E
GAMEPAD_CONNECT_UNSPECIFIED: GamepadConnectStatus
GAMEPAD_CONNECT_CONNECTED: GamepadConnectStatus
GAMEPAD_CONNECT_TOO_MANY_PLAYERS: GamepadConnectStatus
GAMEPAD_CONNECT_DISCONNECTED: GamepadConnectStatus
GAMEPAD_CONNECT_FAILED: GamepadConnectStatus
APP_KIND_UNSPECIFIED: AppKind
APP_KIND_GAME: AppKind
APP_KIND_THEATER: AppKind
APP_CONTROL_UNSPECIFIED: AppControl
APP_CONTROL_TOUCH: AppControl
APP_CONTROL_CONTROLLER: AppControl
APP_CONTROL_STEERING: AppControl
APP_INSTALL_STATE_UNSPECIFIED: AppInstallState
APP_INSTALL_STATE_BUILTIN: AppInstallState
APP_INSTALL_STATE_INSTALLED: AppInstallState
APP_INSTALL_STATE_NOT_INSTALLED: AppInstallState
APP_INSTALL_STATE_FAILED: AppInstallState
APP_INSTALL_STATE_DOWNLOADING: AppInstallState
APP_INSTALL_STATE_INSTALL_REQUESTED: AppInstallState
MEDIA_TYPE_UNKNOWN: MediaType
MEDIA_TYPE_SONG: MediaType
MEDIA_TYPE_ALBUM: MediaType
MEDIA_TYPE_PLAYLIST: MediaType
MEDIA_TYPE_ARTIST: MediaType
MEDIA_TYPE_PODCAST: MediaType
MEDIA_TYPE_EPISODE: MediaType
MEDIA_TYPE_STATION: MediaType
MEDIA_TYPE_KARAOKE: MediaType
MEDIA_TYPE_CHANNEL: MediaType
MEDIA_TYPE_RADIO: MediaType
MEDIA_TYPE_AUDIOBOOK: MediaType
MEDIA_TYPE_SPORT: MediaType
MEDIA_TYPE_COLLECTION: MediaType

class Action(_message.Message):
    __slots__ = ("vehicleAction",)
    VEHICLEACTION_FIELD_NUMBER: _ClassVar[int]
    vehicleAction: VehicleAction
    def __init__(self, vehicleAction: _Optional[_Union[VehicleAction, _Mapping]] = ...) -> None: ...

class VehicleAction(_message.Message):
    __slots__ = ("getVehicleData", "remoteStartDrive", "createStreamSession", "streamMessage", "chargingSetLimitAction", "chargingStartStopAction", "drivingClearSpeedLimitPinAction", "drivingSetSpeedLimitAction", "drivingSpeedLimitAction", "hvacAutoAction", "hvacSetPreconditioningMaxAction", "hvacSteeringWheelHeaterAction", "hvacTemperatureAdjustmentAction", "mediaPlayAction", "mediaUpdateVolume", "mediaNextFavorite", "mediaPreviousFavorite", "mediaNextTrack", "mediaPreviousTrack", "navigationRequest", "navigationSuperchargerRequest", "getNearbyChargingSites", "uiSetUpcomingCalendarEntries", "vehicleControlCancelSoftwareUpdateAction", "vehicleControlFlashLightsAction", "vehicleControlHonkHornAction", "vehicleControlResetValetPinAction", "vehicleControlScheduleSoftwareUpdateAction", "vehicleControlSetSentryModeAction", "vehicleControlSetValetModeAction", "vehicleControlSunroofOpenCloseAction", "vehicleControlTriggerHomelinkAction", "vehicleControlWindowAction", "hvacBioweaponModeAction", "hvacSeatHeaterActions", "vehicleDataSubscription", "vehicleDataAck", "vitalsSubscription", "vitalsAck", "scheduledChargingAction", "scheduledDepartureAction", "setChargingAmpsAction", "hvacClimateKeeperAction", "hvacRecirculationAction", "ping", "dashcamSaveClipAction", "autoSeatClimateAction", "hvacSeatCoolerActions", "setCabinOverheatProtectionAction", "piiKeyRequest", "pseudonymSyncRequest", "navigationGpsRequest", "setVehicleNameAction", "setRateTariffRequest", "getRateTariffRequest", "videoRequestAction", "takeDrivenoteAction", "chargePortDoorClose", "chargePortDoorOpen", "bluetoothClassicPairingRequest", "boomboxAction", "guestModeAction", "setCopTempAction", "addManagedChargingSiteRequest", "removeManagedChargingSiteRequest", "navigationRouteAction", "autoStwHeatAction", "stwHeatLevelAction", "eraseUserDataAction", "getManagedChargingSitesRequest", "updateChargeOnSolarFeatureRequest", "getChargeOnSolarFeatureRequest", "vehicleControlSetPinToDriveAction", "vehicleControlResetPinToDriveAction", "drivingClearSpeedLimitPinAdminAction", "setOutletsOnOffAction", "setOutletTimerAction", "setOutletSocLimitAction", "setPowerFeedOnOffAction", "setPowerFeedTimerAction", "setPowerFeedSocLimitAction", "setTrailerLightTestStartStopAction", "setTruckBedLightAutoStateAction", "setTruckBedLightBrightnessAction", "vehicleControlResetPinToDriveAdminAction", "navigationWaypointsRequest", "setPowershareFeatureAction", "setPowershareDischargeLimitAction", "setPowershareRequestAction", "setTentModeRequestAction", "setFrontZoneLightRequestAction", "setRearZoneLightRequestAction", "addChargeScheduleAction", "removeChargeScheduleAction", "addPreconditionScheduleAction", "removePreconditionScheduleAction", "setLightbarBrightnessAction", "setLightbarMiddleAction", "setLightbarDitchAction", "getMessagesAction", "teslaAuthResponseAction", "navigationGpsDestinationRequest", "batchRemovePreconditionSchedulesAction", "batchRemoveChargeSchedulesAction", "parentalControlsClearPinAction", "parentalControlsClearPinAdminAction", "parentalControlsAction", "parentalControlsEnableSettingsAction", "parentalControlsSetSpeedLimitAction", "cancelSohTestAction", "stopLightShowAction", "startLightShowAction", "setSuspensionLevelAction", "setDischargeLimitAction", "setLowPowerModeAction", "setTemperatureUnitAction", "setDistanceUnitAction", "setTimeDisplayFormatAction", "setTirePressureUnitAction", "setEnergyDisplayFormatAction", "setKeepAccessoryPowerModeAction", "setupCloudProfileWithLocalProfileUuidAction", "getLocalProfilesForVaultUuidAction", "fetchKeysInfoAction", "deleteDashcamClipsAction", "formatUsbAction", "setUpkeepUsernameAction", "bandwidthTest", "setPhoneSettingPreferencesAction", "gamepadInputAction", "gamepadConnectAction", "launchAppAction", "getAppCatalogAction", "mediaSearchAction", "playMediaAction", "getAppStatusesAction", "getUpNextQueueAction", "mediaSeek", "mediaPlaybackControl", "playFromQueueAction", "cancelVehicleDataSubscription", "mediaRequestLoginUrlAction", "mediaSignOutAction", "prepareMobileUploadAction", "putMobileUploadChunkAction", "displayStateAction", "acknowledgeMediaLoginAction", "drivingSetCruiseSpeedLimitAction", "setDeckLightAction", "setKeepOnCabin12vPortAction", "setKeepOnCabin48vPortAction", "manualPreconditioningAction", "setMobileAppCapabilitiesAction", "dropNominalSuccessResponses", "clientTimestamp")
    GETVEHICLEDATA_FIELD_NUMBER: _ClassVar[int]
    REMOTESTARTDRIVE_FIELD_NUMBER: _ClassVar[int]
    CREATESTREAMSESSION_FIELD_NUMBER: _ClassVar[int]
    STREAMMESSAGE_FIELD_NUMBER: _ClassVar[int]
    CHARGINGSETLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    CHARGINGSTARTSTOPACTION_FIELD_NUMBER: _ClassVar[int]
    DRIVINGCLEARSPEEDLIMITPINACTION_FIELD_NUMBER: _ClassVar[int]
    DRIVINGSETSPEEDLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    DRIVINGSPEEDLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    HVACAUTOACTION_FIELD_NUMBER: _ClassVar[int]
    HVACSETPRECONDITIONINGMAXACTION_FIELD_NUMBER: _ClassVar[int]
    HVACSTEERINGWHEELHEATERACTION_FIELD_NUMBER: _ClassVar[int]
    HVACTEMPERATUREADJUSTMENTACTION_FIELD_NUMBER: _ClassVar[int]
    MEDIAPLAYACTION_FIELD_NUMBER: _ClassVar[int]
    MEDIAUPDATEVOLUME_FIELD_NUMBER: _ClassVar[int]
    MEDIANEXTFAVORITE_FIELD_NUMBER: _ClassVar[int]
    MEDIAPREVIOUSFAVORITE_FIELD_NUMBER: _ClassVar[int]
    MEDIANEXTTRACK_FIELD_NUMBER: _ClassVar[int]
    MEDIAPREVIOUSTRACK_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONREQUEST_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONSUPERCHARGERREQUEST_FIELD_NUMBER: _ClassVar[int]
    GETNEARBYCHARGINGSITES_FIELD_NUMBER: _ClassVar[int]
    UISETUPCOMINGCALENDARENTRIES_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLCANCELSOFTWAREUPDATEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLFLASHLIGHTSACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLHONKHORNACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLRESETVALETPINACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLSCHEDULESOFTWAREUPDATEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLSETSENTRYMODEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLSETVALETMODEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLSUNROOFOPENCLOSEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLTRIGGERHOMELINKACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLWINDOWACTION_FIELD_NUMBER: _ClassVar[int]
    HVACBIOWEAPONMODEACTION_FIELD_NUMBER: _ClassVar[int]
    HVACSEATHEATERACTIONS_FIELD_NUMBER: _ClassVar[int]
    VEHICLEDATASUBSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLEDATAACK_FIELD_NUMBER: _ClassVar[int]
    VITALSSUBSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    VITALSACK_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEDCHARGINGACTION_FIELD_NUMBER: _ClassVar[int]
    SCHEDULEDDEPARTUREACTION_FIELD_NUMBER: _ClassVar[int]
    SETCHARGINGAMPSACTION_FIELD_NUMBER: _ClassVar[int]
    HVACCLIMATEKEEPERACTION_FIELD_NUMBER: _ClassVar[int]
    HVACRECIRCULATIONACTION_FIELD_NUMBER: _ClassVar[int]
    PING_FIELD_NUMBER: _ClassVar[int]
    DASHCAMSAVECLIPACTION_FIELD_NUMBER: _ClassVar[int]
    AUTOSEATCLIMATEACTION_FIELD_NUMBER: _ClassVar[int]
    HVACSEATCOOLERACTIONS_FIELD_NUMBER: _ClassVar[int]
    SETCABINOVERHEATPROTECTIONACTION_FIELD_NUMBER: _ClassVar[int]
    PIIKEYREQUEST_FIELD_NUMBER: _ClassVar[int]
    PSEUDONYMSYNCREQUEST_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONGPSREQUEST_FIELD_NUMBER: _ClassVar[int]
    SETVEHICLENAMEACTION_FIELD_NUMBER: _ClassVar[int]
    SETRATETARIFFREQUEST_FIELD_NUMBER: _ClassVar[int]
    GETRATETARIFFREQUEST_FIELD_NUMBER: _ClassVar[int]
    VIDEOREQUESTACTION_FIELD_NUMBER: _ClassVar[int]
    TAKEDRIVENOTEACTION_FIELD_NUMBER: _ClassVar[int]
    CHARGEPORTDOORCLOSE_FIELD_NUMBER: _ClassVar[int]
    CHARGEPORTDOOROPEN_FIELD_NUMBER: _ClassVar[int]
    BLUETOOTHCLASSICPAIRINGREQUEST_FIELD_NUMBER: _ClassVar[int]
    BOOMBOXACTION_FIELD_NUMBER: _ClassVar[int]
    GUESTMODEACTION_FIELD_NUMBER: _ClassVar[int]
    SETCOPTEMPACTION_FIELD_NUMBER: _ClassVar[int]
    ADDMANAGEDCHARGINGSITEREQUEST_FIELD_NUMBER: _ClassVar[int]
    REMOVEMANAGEDCHARGINGSITEREQUEST_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONROUTEACTION_FIELD_NUMBER: _ClassVar[int]
    AUTOSTWHEATACTION_FIELD_NUMBER: _ClassVar[int]
    STWHEATLEVELACTION_FIELD_NUMBER: _ClassVar[int]
    ERASEUSERDATAACTION_FIELD_NUMBER: _ClassVar[int]
    GETMANAGEDCHARGINGSITESREQUEST_FIELD_NUMBER: _ClassVar[int]
    UPDATECHARGEONSOLARFEATUREREQUEST_FIELD_NUMBER: _ClassVar[int]
    GETCHARGEONSOLARFEATUREREQUEST_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLSETPINTODRIVEACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLRESETPINTODRIVEACTION_FIELD_NUMBER: _ClassVar[int]
    DRIVINGCLEARSPEEDLIMITPINADMINACTION_FIELD_NUMBER: _ClassVar[int]
    SETOUTLETSONOFFACTION_FIELD_NUMBER: _ClassVar[int]
    SETOUTLETTIMERACTION_FIELD_NUMBER: _ClassVar[int]
    SETOUTLETSOCLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    SETPOWERFEEDONOFFACTION_FIELD_NUMBER: _ClassVar[int]
    SETPOWERFEEDTIMERACTION_FIELD_NUMBER: _ClassVar[int]
    SETPOWERFEEDSOCLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    SETTRAILERLIGHTTESTSTARTSTOPACTION_FIELD_NUMBER: _ClassVar[int]
    SETTRUCKBEDLIGHTAUTOSTATEACTION_FIELD_NUMBER: _ClassVar[int]
    SETTRUCKBEDLIGHTBRIGHTNESSACTION_FIELD_NUMBER: _ClassVar[int]
    VEHICLECONTROLRESETPINTODRIVEADMINACTION_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONWAYPOINTSREQUEST_FIELD_NUMBER: _ClassVar[int]
    SETPOWERSHAREFEATUREACTION_FIELD_NUMBER: _ClassVar[int]
    SETPOWERSHAREDISCHARGELIMITACTION_FIELD_NUMBER: _ClassVar[int]
    SETPOWERSHAREREQUESTACTION_FIELD_NUMBER: _ClassVar[int]
    SETTENTMODEREQUESTACTION_FIELD_NUMBER: _ClassVar[int]
    SETFRONTZONELIGHTREQUESTACTION_FIELD_NUMBER: _ClassVar[int]
    SETREARZONELIGHTREQUESTACTION_FIELD_NUMBER: _ClassVar[int]
    ADDCHARGESCHEDULEACTION_FIELD_NUMBER: _ClassVar[int]
    REMOVECHARGESCHEDULEACTION_FIELD_NUMBER: _ClassVar[int]
    ADDPRECONDITIONSCHEDULEACTION_FIELD_NUMBER: _ClassVar[int]
    REMOVEPRECONDITIONSCHEDULEACTION_FIELD_NUMBER: _ClassVar[int]
    SETLIGHTBARBRIGHTNESSACTION_FIELD_NUMBER: _ClassVar[int]
    SETLIGHTBARMIDDLEACTION_FIELD_NUMBER: _ClassVar[int]
    SETLIGHTBARDITCHACTION_FIELD_NUMBER: _ClassVar[int]
    GETMESSAGESACTION_FIELD_NUMBER: _ClassVar[int]
    TESLAAUTHRESPONSEACTION_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONGPSDESTINATIONREQUEST_FIELD_NUMBER: _ClassVar[int]
    BATCHREMOVEPRECONDITIONSCHEDULESACTION_FIELD_NUMBER: _ClassVar[int]
    BATCHREMOVECHARGESCHEDULESACTION_FIELD_NUMBER: _ClassVar[int]
    PARENTALCONTROLSCLEARPINACTION_FIELD_NUMBER: _ClassVar[int]
    PARENTALCONTROLSCLEARPINADMINACTION_FIELD_NUMBER: _ClassVar[int]
    PARENTALCONTROLSACTION_FIELD_NUMBER: _ClassVar[int]
    PARENTALCONTROLSENABLESETTINGSACTION_FIELD_NUMBER: _ClassVar[int]
    PARENTALCONTROLSSETSPEEDLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    CANCELSOHTESTACTION_FIELD_NUMBER: _ClassVar[int]
    STOPLIGHTSHOWACTION_FIELD_NUMBER: _ClassVar[int]
    STARTLIGHTSHOWACTION_FIELD_NUMBER: _ClassVar[int]
    SETSUSPENSIONLEVELACTION_FIELD_NUMBER: _ClassVar[int]
    SETDISCHARGELIMITACTION_FIELD_NUMBER: _ClassVar[int]
    SETLOWPOWERMODEACTION_FIELD_NUMBER: _ClassVar[int]
    SETTEMPERATUREUNITACTION_FIELD_NUMBER: _ClassVar[int]
    SETDISTANCEUNITACTION_FIELD_NUMBER: _ClassVar[int]
    SETTIMEDISPLAYFORMATACTION_FIELD_NUMBER: _ClassVar[int]
    SETTIREPRESSUREUNITACTION_FIELD_NUMBER: _ClassVar[int]
    SETENERGYDISPLAYFORMATACTION_FIELD_NUMBER: _ClassVar[int]
    SETKEEPACCESSORYPOWERMODEACTION_FIELD_NUMBER: _ClassVar[int]
    SETUPCLOUDPROFILEWITHLOCALPROFILEUUIDACTION_FIELD_NUMBER: _ClassVar[int]
    GETLOCALPROFILESFORVAULTUUIDACTION_FIELD_NUMBER: _ClassVar[int]
    FETCHKEYSINFOACTION_FIELD_NUMBER: _ClassVar[int]
    DELETEDASHCAMCLIPSACTION_FIELD_NUMBER: _ClassVar[int]
    FORMATUSBACTION_FIELD_NUMBER: _ClassVar[int]
    SETUPKEEPUSERNAMEACTION_FIELD_NUMBER: _ClassVar[int]
    BANDWIDTHTEST_FIELD_NUMBER: _ClassVar[int]
    SETPHONESETTINGPREFERENCESACTION_FIELD_NUMBER: _ClassVar[int]
    GAMEPADINPUTACTION_FIELD_NUMBER: _ClassVar[int]
    GAMEPADCONNECTACTION_FIELD_NUMBER: _ClassVar[int]
    LAUNCHAPPACTION_FIELD_NUMBER: _ClassVar[int]
    GETAPPCATALOGACTION_FIELD_NUMBER: _ClassVar[int]
    MEDIASEARCHACTION_FIELD_NUMBER: _ClassVar[int]
    PLAYMEDIAACTION_FIELD_NUMBER: _ClassVar[int]
    GETAPPSTATUSESACTION_FIELD_NUMBER: _ClassVar[int]
    GETUPNEXTQUEUEACTION_FIELD_NUMBER: _ClassVar[int]
    MEDIASEEK_FIELD_NUMBER: _ClassVar[int]
    MEDIAPLAYBACKCONTROL_FIELD_NUMBER: _ClassVar[int]
    PLAYFROMQUEUEACTION_FIELD_NUMBER: _ClassVar[int]
    CANCELVEHICLEDATASUBSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MEDIAREQUESTLOGINURLACTION_FIELD_NUMBER: _ClassVar[int]
    MEDIASIGNOUTACTION_FIELD_NUMBER: _ClassVar[int]
    PREPAREMOBILEUPLOADACTION_FIELD_NUMBER: _ClassVar[int]
    PUTMOBILEUPLOADCHUNKACTION_FIELD_NUMBER: _ClassVar[int]
    DISPLAYSTATEACTION_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGEMEDIALOGINACTION_FIELD_NUMBER: _ClassVar[int]
    DRIVINGSETCRUISESPEEDLIMITACTION_FIELD_NUMBER: _ClassVar[int]
    SETDECKLIGHTACTION_FIELD_NUMBER: _ClassVar[int]
    SETKEEPONCABIN12VPORTACTION_FIELD_NUMBER: _ClassVar[int]
    SETKEEPONCABIN48VPORTACTION_FIELD_NUMBER: _ClassVar[int]
    MANUALPRECONDITIONINGACTION_FIELD_NUMBER: _ClassVar[int]
    SETMOBILEAPPCAPABILITIESACTION_FIELD_NUMBER: _ClassVar[int]
    DROPNOMINALSUCCESSRESPONSES_FIELD_NUMBER: _ClassVar[int]
    CLIENTTIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    getVehicleData: GetVehicleData
    remoteStartDrive: RemoteStartDrive
    createStreamSession: CreateStreamSession
    streamMessage: StreamMessage
    chargingSetLimitAction: ChargingSetLimitAction
    chargingStartStopAction: ChargingStartStopAction
    drivingClearSpeedLimitPinAction: DrivingClearSpeedLimitPinAction
    drivingSetSpeedLimitAction: DrivingSetSpeedLimitAction
    drivingSpeedLimitAction: DrivingSpeedLimitAction
    hvacAutoAction: HvacAutoAction
    hvacSetPreconditioningMaxAction: HvacSetPreconditioningMaxAction
    hvacSteeringWheelHeaterAction: HvacSteeringWheelHeaterAction
    hvacTemperatureAdjustmentAction: HvacTemperatureAdjustmentAction
    mediaPlayAction: MediaPlayAction
    mediaUpdateVolume: MediaUpdateVolume
    mediaNextFavorite: MediaNextFavorite
    mediaPreviousFavorite: MediaPreviousFavorite
    mediaNextTrack: MediaNextTrack
    mediaPreviousTrack: MediaPreviousTrack
    navigationRequest: NavigationRequest
    navigationSuperchargerRequest: NavigationSuperchargerRequest
    getNearbyChargingSites: GetNearbyChargingSites
    uiSetUpcomingCalendarEntries: UiSetUpcomingCalendarEntries
    vehicleControlCancelSoftwareUpdateAction: VehicleControlCancelSoftwareUpdateAction
    vehicleControlFlashLightsAction: VehicleControlFlashLightsAction
    vehicleControlHonkHornAction: VehicleControlHonkHornAction
    vehicleControlResetValetPinAction: VehicleControlResetValetPinAction
    vehicleControlScheduleSoftwareUpdateAction: VehicleControlScheduleSoftwareUpdateAction
    vehicleControlSetSentryModeAction: VehicleControlSetSentryModeAction
    vehicleControlSetValetModeAction: VehicleControlSetValetModeAction
    vehicleControlSunroofOpenCloseAction: VehicleControlSunroofOpenCloseAction
    vehicleControlTriggerHomelinkAction: VehicleControlTriggerHomelinkAction
    vehicleControlWindowAction: VehicleControlWindowAction
    hvacBioweaponModeAction: HvacBioweaponModeAction
    hvacSeatHeaterActions: HvacSeatHeaterActions
    vehicleDataSubscription: VehicleDataSubscription
    vehicleDataAck: VehicleDataAck
    vitalsSubscription: VitalsSubscription
    vitalsAck: VitalsAck
    scheduledChargingAction: ScheduledChargingAction
    scheduledDepartureAction: ScheduledDepartureAction
    setChargingAmpsAction: SetChargingAmpsAction
    hvacClimateKeeperAction: HvacClimateKeeperAction
    hvacRecirculationAction: HvacRecirculationAction
    ping: Ping
    dashcamSaveClipAction: DashcamSaveClipAction
    autoSeatClimateAction: AutoSeatClimateAction
    hvacSeatCoolerActions: HvacSeatCoolerActions
    setCabinOverheatProtectionAction: SetCabinOverheatProtectionAction
    piiKeyRequest: PiiKeyRequest
    pseudonymSyncRequest: PseudonymSyncRequest
    navigationGpsRequest: NavigationGpsRequest
    setVehicleNameAction: SetVehicleNameAction
    setRateTariffRequest: SetRateTariffRequest
    getRateTariffRequest: GetRateTariffRequest
    videoRequestAction: VideoRequestAction
    takeDrivenoteAction: TakeDrivenoteAction
    chargePortDoorClose: ChargePortDoorClose
    chargePortDoorOpen: ChargePortDoorOpen
    bluetoothClassicPairingRequest: BluetoothClassicPairingRequest
    boomboxAction: BoomboxAction
    guestModeAction: _vehicle_pb2.VehicleState.GuestMode
    setCopTempAction: SetCopTempAction
    addManagedChargingSiteRequest: AddManagedChargingSiteRequest
    removeManagedChargingSiteRequest: RemoveManagedChargingSiteRequest
    navigationRouteAction: NavigationRouteAction
    autoStwHeatAction: AutoStwHeatAction
    stwHeatLevelAction: StwHeatLevelAction
    eraseUserDataAction: EraseUserDataAction
    getManagedChargingSitesRequest: GetManagedChargingSitesRequest
    updateChargeOnSolarFeatureRequest: UpdateChargeOnSolarFeatureRequest
    getChargeOnSolarFeatureRequest: GetChargeOnSolarFeatureRequest
    vehicleControlSetPinToDriveAction: VehicleControlSetPinToDriveAction
    vehicleControlResetPinToDriveAction: VehicleControlResetPinToDriveAction
    drivingClearSpeedLimitPinAdminAction: DrivingClearSpeedLimitPinAdminAction
    setOutletsOnOffAction: SetOutletsOnOffAction
    setOutletTimerAction: SetOutletTimerAction
    setOutletSocLimitAction: SetOutletSocLimitAction
    setPowerFeedOnOffAction: SetPowerFeedOnOffAction
    setPowerFeedTimerAction: SetPowerFeedTimerAction
    setPowerFeedSocLimitAction: SetPowerFeedSocLimitAction
    setTrailerLightTestStartStopAction: SetTrailerLightTestStartStopAction
    setTruckBedLightAutoStateAction: SetTruckBedLightAutoStateAction
    setTruckBedLightBrightnessAction: SetTruckBedLightBrightnessAction
    vehicleControlResetPinToDriveAdminAction: VehicleControlResetPinToDriveAdminAction
    navigationWaypointsRequest: NavigationWaypointsRequest
    setPowershareFeatureAction: SetPowershareFeatureAction
    setPowershareDischargeLimitAction: SetPowershareDischargeLimitAction
    setPowershareRequestAction: SetPowershareRequestAction
    setTentModeRequestAction: SetTentModeRequestAction
    setFrontZoneLightRequestAction: SetZoneLightRequestAction
    setRearZoneLightRequestAction: SetZoneLightRequestAction
    addChargeScheduleAction: _common_pb2.ChargeSchedule
    removeChargeScheduleAction: RemoveChargeScheduleAction
    addPreconditionScheduleAction: _common_pb2.PreconditionSchedule
    removePreconditionScheduleAction: RemovePreconditionScheduleAction
    setLightbarBrightnessAction: SetLightbarBrightnessAction
    setLightbarMiddleAction: SetLightbarMiddleAction
    setLightbarDitchAction: SetLightbarDitchAction
    getMessagesAction: GetMessagesAction
    teslaAuthResponseAction: TeslaAuthResponseAction
    navigationGpsDestinationRequest: NavigationGpsDestinationRequest
    batchRemovePreconditionSchedulesAction: BatchRemovePreconditionSchedulesAction
    batchRemoveChargeSchedulesAction: BatchRemoveChargeSchedulesAction
    parentalControlsClearPinAction: ParentalControlsClearPinAction
    parentalControlsClearPinAdminAction: ParentalControlsClearPinAdminAction
    parentalControlsAction: ParentalControlsAction
    parentalControlsEnableSettingsAction: ParentalControlsEnableSettingsAction
    parentalControlsSetSpeedLimitAction: ParentalControlsSetSpeedLimitAction
    cancelSohTestAction: CancelSohTestAction
    stopLightShowAction: StopLightShowAction
    startLightShowAction: StartLightShowAction
    setSuspensionLevelAction: SetSuspensionLevelAction
    setDischargeLimitAction: SetDischargeLimitAction
    setLowPowerModeAction: SetLowPowerModeAction
    setTemperatureUnitAction: SetTemperatureUnitAction
    setDistanceUnitAction: SetDistanceUnitAction
    setTimeDisplayFormatAction: SetTimeDisplayFormatAction
    setTirePressureUnitAction: SetTirePressureUnitAction
    setEnergyDisplayFormatAction: SetEnergyDisplayFormatAction
    setKeepAccessoryPowerModeAction: SetKeepAccessoryPowerModeAction
    setupCloudProfileWithLocalProfileUuidAction: SetupCloudProfileWithLocalProfileUuidAction
    getLocalProfilesForVaultUuidAction: GetLocalProfilesForVaultUuidAction
    fetchKeysInfoAction: FetchKeysInfoAction
    deleteDashcamClipsAction: DeleteDashcamClipsAction
    formatUsbAction: FormatUSBAction
    setUpkeepUsernameAction: SetUpkeepUsernameAction
    bandwidthTest: BandwidthTest
    setPhoneSettingPreferencesAction: SetPhoneSettingPreferencesAction
    gamepadInputAction: GamepadInputAction
    gamepadConnectAction: GamepadConnectAction
    launchAppAction: LaunchAppAction
    getAppCatalogAction: GetAppCatalogAction
    mediaSearchAction: MediaSearchAction
    playMediaAction: PlayMediaAction
    getAppStatusesAction: GetAppStatusesAction
    getUpNextQueueAction: GetUpNextQueueAction
    mediaSeek: MediaSeek
    mediaPlaybackControl: MediaPlaybackControl
    playFromQueueAction: PlayFromQueueAction
    cancelVehicleDataSubscription: CancelVehicleDataSubscription
    mediaRequestLoginUrlAction: MediaRequestLoginUrlAction
    mediaSignOutAction: MediaSignOutAction
    prepareMobileUploadAction: PrepareMobileUploadAction
    putMobileUploadChunkAction: PutMobileUploadChunkAction
    displayStateAction: DisplayStateAction
    acknowledgeMediaLoginAction: AcknowledgeMediaLoginAction
    drivingSetCruiseSpeedLimitAction: DrivingSetCruiseSpeedLimitAction
    setDeckLightAction: SetDeckLightAction
    setKeepOnCabin12vPortAction: SetKeepOnCabin12vPortAction
    setKeepOnCabin48vPortAction: SetKeepOnCabin48vPortAction
    manualPreconditioningAction: ManualPreconditioningAction
    setMobileAppCapabilitiesAction: SetMobileAppCapabilitiesAction
    dropNominalSuccessResponses: bool
    clientTimestamp: _timestamp_pb2.Timestamp
    def __init__(self, getVehicleData: _Optional[_Union[GetVehicleData, _Mapping]] = ..., remoteStartDrive: _Optional[_Union[RemoteStartDrive, _Mapping]] = ..., createStreamSession: _Optional[_Union[CreateStreamSession, _Mapping]] = ..., streamMessage: _Optional[_Union[StreamMessage, _Mapping]] = ..., chargingSetLimitAction: _Optional[_Union[ChargingSetLimitAction, _Mapping]] = ..., chargingStartStopAction: _Optional[_Union[ChargingStartStopAction, _Mapping]] = ..., drivingClearSpeedLimitPinAction: _Optional[_Union[DrivingClearSpeedLimitPinAction, _Mapping]] = ..., drivingSetSpeedLimitAction: _Optional[_Union[DrivingSetSpeedLimitAction, _Mapping]] = ..., drivingSpeedLimitAction: _Optional[_Union[DrivingSpeedLimitAction, _Mapping]] = ..., hvacAutoAction: _Optional[_Union[HvacAutoAction, _Mapping]] = ..., hvacSetPreconditioningMaxAction: _Optional[_Union[HvacSetPreconditioningMaxAction, _Mapping]] = ..., hvacSteeringWheelHeaterAction: _Optional[_Union[HvacSteeringWheelHeaterAction, _Mapping]] = ..., hvacTemperatureAdjustmentAction: _Optional[_Union[HvacTemperatureAdjustmentAction, _Mapping]] = ..., mediaPlayAction: _Optional[_Union[MediaPlayAction, _Mapping]] = ..., mediaUpdateVolume: _Optional[_Union[MediaUpdateVolume, _Mapping]] = ..., mediaNextFavorite: _Optional[_Union[MediaNextFavorite, _Mapping]] = ..., mediaPreviousFavorite: _Optional[_Union[MediaPreviousFavorite, _Mapping]] = ..., mediaNextTrack: _Optional[_Union[MediaNextTrack, _Mapping]] = ..., mediaPreviousTrack: _Optional[_Union[MediaPreviousTrack, _Mapping]] = ..., navigationRequest: _Optional[_Union[NavigationRequest, _Mapping]] = ..., navigationSuperchargerRequest: _Optional[_Union[NavigationSuperchargerRequest, _Mapping]] = ..., getNearbyChargingSites: _Optional[_Union[GetNearbyChargingSites, _Mapping]] = ..., uiSetUpcomingCalendarEntries: _Optional[_Union[UiSetUpcomingCalendarEntries, _Mapping]] = ..., vehicleControlCancelSoftwareUpdateAction: _Optional[_Union[VehicleControlCancelSoftwareUpdateAction, _Mapping]] = ..., vehicleControlFlashLightsAction: _Optional[_Union[VehicleControlFlashLightsAction, _Mapping]] = ..., vehicleControlHonkHornAction: _Optional[_Union[VehicleControlHonkHornAction, _Mapping]] = ..., vehicleControlResetValetPinAction: _Optional[_Union[VehicleControlResetValetPinAction, _Mapping]] = ..., vehicleControlScheduleSoftwareUpdateAction: _Optional[_Union[VehicleControlScheduleSoftwareUpdateAction, _Mapping]] = ..., vehicleControlSetSentryModeAction: _Optional[_Union[VehicleControlSetSentryModeAction, _Mapping]] = ..., vehicleControlSetValetModeAction: _Optional[_Union[VehicleControlSetValetModeAction, _Mapping]] = ..., vehicleControlSunroofOpenCloseAction: _Optional[_Union[VehicleControlSunroofOpenCloseAction, _Mapping]] = ..., vehicleControlTriggerHomelinkAction: _Optional[_Union[VehicleControlTriggerHomelinkAction, _Mapping]] = ..., vehicleControlWindowAction: _Optional[_Union[VehicleControlWindowAction, _Mapping]] = ..., hvacBioweaponModeAction: _Optional[_Union[HvacBioweaponModeAction, _Mapping]] = ..., hvacSeatHeaterActions: _Optional[_Union[HvacSeatHeaterActions, _Mapping]] = ..., vehicleDataSubscription: _Optional[_Union[VehicleDataSubscription, _Mapping]] = ..., vehicleDataAck: _Optional[_Union[VehicleDataAck, _Mapping]] = ..., vitalsSubscription: _Optional[_Union[VitalsSubscription, _Mapping]] = ..., vitalsAck: _Optional[_Union[VitalsAck, _Mapping]] = ..., scheduledChargingAction: _Optional[_Union[ScheduledChargingAction, _Mapping]] = ..., scheduledDepartureAction: _Optional[_Union[ScheduledDepartureAction, _Mapping]] = ..., setChargingAmpsAction: _Optional[_Union[SetChargingAmpsAction, _Mapping]] = ..., hvacClimateKeeperAction: _Optional[_Union[HvacClimateKeeperAction, _Mapping]] = ..., hvacRecirculationAction: _Optional[_Union[HvacRecirculationAction, _Mapping]] = ..., ping: _Optional[_Union[Ping, _Mapping]] = ..., dashcamSaveClipAction: _Optional[_Union[DashcamSaveClipAction, _Mapping]] = ..., autoSeatClimateAction: _Optional[_Union[AutoSeatClimateAction, _Mapping]] = ..., hvacSeatCoolerActions: _Optional[_Union[HvacSeatCoolerActions, _Mapping]] = ..., setCabinOverheatProtectionAction: _Optional[_Union[SetCabinOverheatProtectionAction, _Mapping]] = ..., piiKeyRequest: _Optional[_Union[PiiKeyRequest, _Mapping]] = ..., pseudonymSyncRequest: _Optional[_Union[PseudonymSyncRequest, _Mapping]] = ..., navigationGpsRequest: _Optional[_Union[NavigationGpsRequest, _Mapping]] = ..., setVehicleNameAction: _Optional[_Union[SetVehicleNameAction, _Mapping]] = ..., setRateTariffRequest: _Optional[_Union[SetRateTariffRequest, _Mapping]] = ..., getRateTariffRequest: _Optional[_Union[GetRateTariffRequest, _Mapping]] = ..., videoRequestAction: _Optional[_Union[VideoRequestAction, _Mapping]] = ..., takeDrivenoteAction: _Optional[_Union[TakeDrivenoteAction, _Mapping]] = ..., chargePortDoorClose: _Optional[_Union[ChargePortDoorClose, _Mapping]] = ..., chargePortDoorOpen: _Optional[_Union[ChargePortDoorOpen, _Mapping]] = ..., bluetoothClassicPairingRequest: _Optional[_Union[BluetoothClassicPairingRequest, _Mapping]] = ..., boomboxAction: _Optional[_Union[BoomboxAction, _Mapping]] = ..., guestModeAction: _Optional[_Union[_vehicle_pb2.VehicleState.GuestMode, _Mapping]] = ..., setCopTempAction: _Optional[_Union[SetCopTempAction, _Mapping]] = ..., addManagedChargingSiteRequest: _Optional[_Union[AddManagedChargingSiteRequest, _Mapping]] = ..., removeManagedChargingSiteRequest: _Optional[_Union[RemoveManagedChargingSiteRequest, _Mapping]] = ..., navigationRouteAction: _Optional[_Union[NavigationRouteAction, _Mapping]] = ..., autoStwHeatAction: _Optional[_Union[AutoStwHeatAction, _Mapping]] = ..., stwHeatLevelAction: _Optional[_Union[StwHeatLevelAction, _Mapping]] = ..., eraseUserDataAction: _Optional[_Union[EraseUserDataAction, _Mapping]] = ..., getManagedChargingSitesRequest: _Optional[_Union[GetManagedChargingSitesRequest, _Mapping]] = ..., updateChargeOnSolarFeatureRequest: _Optional[_Union[UpdateChargeOnSolarFeatureRequest, _Mapping]] = ..., getChargeOnSolarFeatureRequest: _Optional[_Union[GetChargeOnSolarFeatureRequest, _Mapping]] = ..., vehicleControlSetPinToDriveAction: _Optional[_Union[VehicleControlSetPinToDriveAction, _Mapping]] = ..., vehicleControlResetPinToDriveAction: _Optional[_Union[VehicleControlResetPinToDriveAction, _Mapping]] = ..., drivingClearSpeedLimitPinAdminAction: _Optional[_Union[DrivingClearSpeedLimitPinAdminAction, _Mapping]] = ..., setOutletsOnOffAction: _Optional[_Union[SetOutletsOnOffAction, _Mapping]] = ..., setOutletTimerAction: _Optional[_Union[SetOutletTimerAction, _Mapping]] = ..., setOutletSocLimitAction: _Optional[_Union[SetOutletSocLimitAction, _Mapping]] = ..., setPowerFeedOnOffAction: _Optional[_Union[SetPowerFeedOnOffAction, _Mapping]] = ..., setPowerFeedTimerAction: _Optional[_Union[SetPowerFeedTimerAction, _Mapping]] = ..., setPowerFeedSocLimitAction: _Optional[_Union[SetPowerFeedSocLimitAction, _Mapping]] = ..., setTrailerLightTestStartStopAction: _Optional[_Union[SetTrailerLightTestStartStopAction, _Mapping]] = ..., setTruckBedLightAutoStateAction: _Optional[_Union[SetTruckBedLightAutoStateAction, _Mapping]] = ..., setTruckBedLightBrightnessAction: _Optional[_Union[SetTruckBedLightBrightnessAction, _Mapping]] = ..., vehicleControlResetPinToDriveAdminAction: _Optional[_Union[VehicleControlResetPinToDriveAdminAction, _Mapping]] = ..., navigationWaypointsRequest: _Optional[_Union[NavigationWaypointsRequest, _Mapping]] = ..., setPowershareFeatureAction: _Optional[_Union[SetPowershareFeatureAction, _Mapping]] = ..., setPowershareDischargeLimitAction: _Optional[_Union[SetPowershareDischargeLimitAction, _Mapping]] = ..., setPowershareRequestAction: _Optional[_Union[SetPowershareRequestAction, _Mapping]] = ..., setTentModeRequestAction: _Optional[_Union[SetTentModeRequestAction, _Mapping]] = ..., setFrontZoneLightRequestAction: _Optional[_Union[SetZoneLightRequestAction, _Mapping]] = ..., setRearZoneLightRequestAction: _Optional[_Union[SetZoneLightRequestAction, _Mapping]] = ..., addChargeScheduleAction: _Optional[_Union[_common_pb2.ChargeSchedule, _Mapping]] = ..., removeChargeScheduleAction: _Optional[_Union[RemoveChargeScheduleAction, _Mapping]] = ..., addPreconditionScheduleAction: _Optional[_Union[_common_pb2.PreconditionSchedule, _Mapping]] = ..., removePreconditionScheduleAction: _Optional[_Union[RemovePreconditionScheduleAction, _Mapping]] = ..., setLightbarBrightnessAction: _Optional[_Union[SetLightbarBrightnessAction, _Mapping]] = ..., setLightbarMiddleAction: _Optional[_Union[SetLightbarMiddleAction, _Mapping]] = ..., setLightbarDitchAction: _Optional[_Union[SetLightbarDitchAction, _Mapping]] = ..., getMessagesAction: _Optional[_Union[GetMessagesAction, _Mapping]] = ..., teslaAuthResponseAction: _Optional[_Union[TeslaAuthResponseAction, _Mapping]] = ..., navigationGpsDestinationRequest: _Optional[_Union[NavigationGpsDestinationRequest, _Mapping]] = ..., batchRemovePreconditionSchedulesAction: _Optional[_Union[BatchRemovePreconditionSchedulesAction, _Mapping]] = ..., batchRemoveChargeSchedulesAction: _Optional[_Union[BatchRemoveChargeSchedulesAction, _Mapping]] = ..., parentalControlsClearPinAction: _Optional[_Union[ParentalControlsClearPinAction, _Mapping]] = ..., parentalControlsClearPinAdminAction: _Optional[_Union[ParentalControlsClearPinAdminAction, _Mapping]] = ..., parentalControlsAction: _Optional[_Union[ParentalControlsAction, _Mapping]] = ..., parentalControlsEnableSettingsAction: _Optional[_Union[ParentalControlsEnableSettingsAction, _Mapping]] = ..., parentalControlsSetSpeedLimitAction: _Optional[_Union[ParentalControlsSetSpeedLimitAction, _Mapping]] = ..., cancelSohTestAction: _Optional[_Union[CancelSohTestAction, _Mapping]] = ..., stopLightShowAction: _Optional[_Union[StopLightShowAction, _Mapping]] = ..., startLightShowAction: _Optional[_Union[StartLightShowAction, _Mapping]] = ..., setSuspensionLevelAction: _Optional[_Union[SetSuspensionLevelAction, _Mapping]] = ..., setDischargeLimitAction: _Optional[_Union[SetDischargeLimitAction, _Mapping]] = ..., setLowPowerModeAction: _Optional[_Union[SetLowPowerModeAction, _Mapping]] = ..., setTemperatureUnitAction: _Optional[_Union[SetTemperatureUnitAction, _Mapping]] = ..., setDistanceUnitAction: _Optional[_Union[SetDistanceUnitAction, _Mapping]] = ..., setTimeDisplayFormatAction: _Optional[_Union[SetTimeDisplayFormatAction, _Mapping]] = ..., setTirePressureUnitAction: _Optional[_Union[SetTirePressureUnitAction, _Mapping]] = ..., setEnergyDisplayFormatAction: _Optional[_Union[SetEnergyDisplayFormatAction, _Mapping]] = ..., setKeepAccessoryPowerModeAction: _Optional[_Union[SetKeepAccessoryPowerModeAction, _Mapping]] = ..., setupCloudProfileWithLocalProfileUuidAction: _Optional[_Union[SetupCloudProfileWithLocalProfileUuidAction, _Mapping]] = ..., getLocalProfilesForVaultUuidAction: _Optional[_Union[GetLocalProfilesForVaultUuidAction, _Mapping]] = ..., fetchKeysInfoAction: _Optional[_Union[FetchKeysInfoAction, _Mapping]] = ..., deleteDashcamClipsAction: _Optional[_Union[DeleteDashcamClipsAction, _Mapping]] = ..., formatUsbAction: _Optional[_Union[FormatUSBAction, _Mapping]] = ..., setUpkeepUsernameAction: _Optional[_Union[SetUpkeepUsernameAction, _Mapping]] = ..., bandwidthTest: _Optional[_Union[BandwidthTest, _Mapping]] = ..., setPhoneSettingPreferencesAction: _Optional[_Union[SetPhoneSettingPreferencesAction, _Mapping]] = ..., gamepadInputAction: _Optional[_Union[GamepadInputAction, _Mapping]] = ..., gamepadConnectAction: _Optional[_Union[GamepadConnectAction, _Mapping]] = ..., launchAppAction: _Optional[_Union[LaunchAppAction, _Mapping]] = ..., getAppCatalogAction: _Optional[_Union[GetAppCatalogAction, _Mapping]] = ..., mediaSearchAction: _Optional[_Union[MediaSearchAction, _Mapping]] = ..., playMediaAction: _Optional[_Union[PlayMediaAction, _Mapping]] = ..., getAppStatusesAction: _Optional[_Union[GetAppStatusesAction, _Mapping]] = ..., getUpNextQueueAction: _Optional[_Union[GetUpNextQueueAction, _Mapping]] = ..., mediaSeek: _Optional[_Union[MediaSeek, _Mapping]] = ..., mediaPlaybackControl: _Optional[_Union[MediaPlaybackControl, _Mapping]] = ..., playFromQueueAction: _Optional[_Union[PlayFromQueueAction, _Mapping]] = ..., cancelVehicleDataSubscription: _Optional[_Union[CancelVehicleDataSubscription, _Mapping]] = ..., mediaRequestLoginUrlAction: _Optional[_Union[MediaRequestLoginUrlAction, _Mapping]] = ..., mediaSignOutAction: _Optional[_Union[MediaSignOutAction, _Mapping]] = ..., prepareMobileUploadAction: _Optional[_Union[PrepareMobileUploadAction, _Mapping]] = ..., putMobileUploadChunkAction: _Optional[_Union[PutMobileUploadChunkAction, _Mapping]] = ..., displayStateAction: _Optional[_Union[DisplayStateAction, _Mapping]] = ..., acknowledgeMediaLoginAction: _Optional[_Union[AcknowledgeMediaLoginAction, _Mapping]] = ..., drivingSetCruiseSpeedLimitAction: _Optional[_Union[DrivingSetCruiseSpeedLimitAction, _Mapping]] = ..., setDeckLightAction: _Optional[_Union[SetDeckLightAction, _Mapping]] = ..., setKeepOnCabin12vPortAction: _Optional[_Union[SetKeepOnCabin12vPortAction, _Mapping]] = ..., setKeepOnCabin48vPortAction: _Optional[_Union[SetKeepOnCabin48vPortAction, _Mapping]] = ..., manualPreconditioningAction: _Optional[_Union[ManualPreconditioningAction, _Mapping]] = ..., setMobileAppCapabilitiesAction: _Optional[_Union[SetMobileAppCapabilitiesAction, _Mapping]] = ..., dropNominalSuccessResponses: _Optional[bool] = ..., clientTimestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetVehicleData(_message.Message):
    __slots__ = ("getGuiSettings", "getChargeState", "getClimateState", "getDriveState", "getLegacyVehicleState", "getVehicleConfig", "getLocationState", "getClosuresState", "getParkedAccessoryState", "getChargeScheduleState", "getPreconditioningScheduleState", "getSohState", "getVehicleDetailState", "getTirePressureState", "getMediaState", "getMediaDetailState", "getSoftwareUpdateState", "getVehicleState", "getParentalControlsState", "getAlertState", "getLightShowState", "getVehicleImageState", "getSuspensionState", "getChildPresenceDetectionState", "getMediaNowPlayingState", "getMediaPlaybackProgress", "getMediaVolumeState", "getMediaAuthorizationState", "getDisplayState", "getMediaLoginState", "getKeepOnAccessoryPortsState", "getArcadeState", "getMobileAppNotifyState")
    GETGUISETTINGS_FIELD_NUMBER: _ClassVar[int]
    GETCHARGESTATE_FIELD_NUMBER: _ClassVar[int]
    GETCLIMATESTATE_FIELD_NUMBER: _ClassVar[int]
    GETDRIVESTATE_FIELD_NUMBER: _ClassVar[int]
    GETLEGACYVEHICLESTATE_FIELD_NUMBER: _ClassVar[int]
    GETVEHICLECONFIG_FIELD_NUMBER: _ClassVar[int]
    GETLOCATIONSTATE_FIELD_NUMBER: _ClassVar[int]
    GETCLOSURESSTATE_FIELD_NUMBER: _ClassVar[int]
    GETPARKEDACCESSORYSTATE_FIELD_NUMBER: _ClassVar[int]
    GETCHARGESCHEDULESTATE_FIELD_NUMBER: _ClassVar[int]
    GETPRECONDITIONINGSCHEDULESTATE_FIELD_NUMBER: _ClassVar[int]
    GETSOHSTATE_FIELD_NUMBER: _ClassVar[int]
    GETVEHICLEDETAILSTATE_FIELD_NUMBER: _ClassVar[int]
    GETTIREPRESSURESTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIASTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIADETAILSTATE_FIELD_NUMBER: _ClassVar[int]
    GETSOFTWAREUPDATESTATE_FIELD_NUMBER: _ClassVar[int]
    GETVEHICLESTATE_FIELD_NUMBER: _ClassVar[int]
    GETPARENTALCONTROLSSTATE_FIELD_NUMBER: _ClassVar[int]
    GETALERTSTATE_FIELD_NUMBER: _ClassVar[int]
    GETLIGHTSHOWSTATE_FIELD_NUMBER: _ClassVar[int]
    GETVEHICLEIMAGESTATE_FIELD_NUMBER: _ClassVar[int]
    GETSUSPENSIONSTATE_FIELD_NUMBER: _ClassVar[int]
    GETCHILDPRESENCEDETECTIONSTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIANOWPLAYINGSTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIAPLAYBACKPROGRESS_FIELD_NUMBER: _ClassVar[int]
    GETMEDIAVOLUMESTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIAAUTHORIZATIONSTATE_FIELD_NUMBER: _ClassVar[int]
    GETDISPLAYSTATE_FIELD_NUMBER: _ClassVar[int]
    GETMEDIALOGINSTATE_FIELD_NUMBER: _ClassVar[int]
    GETKEEPONACCESSORYPORTSSTATE_FIELD_NUMBER: _ClassVar[int]
    GETARCADESTATE_FIELD_NUMBER: _ClassVar[int]
    GETMOBILEAPPNOTIFYSTATE_FIELD_NUMBER: _ClassVar[int]
    getGuiSettings: GetGuiSettings
    getChargeState: GetChargeState
    getClimateState: GetClimateState
    getDriveState: GetDriveState
    getLegacyVehicleState: GetLegacyVehicleState
    getVehicleConfig: GetVehicleConfig
    getLocationState: GetLocationState
    getClosuresState: GetClosuresState
    getParkedAccessoryState: GetParkedAccessoryState
    getChargeScheduleState: GetChargeScheduleState
    getPreconditioningScheduleState: GetPreconditioningScheduleState
    getSohState: GetSohState
    getVehicleDetailState: GetVehicleDetailState
    getTirePressureState: GetTirePressureState
    getMediaState: GetMediaState
    getMediaDetailState: GetMediaDetailState
    getSoftwareUpdateState: GetSoftwareUpdateState
    getVehicleState: GetVehicleState
    getParentalControlsState: GetParentalControlsState
    getAlertState: GetAlertState
    getLightShowState: GetLightShowState
    getVehicleImageState: GetVehicleImageState
    getSuspensionState: GetSuspensionState
    getChildPresenceDetectionState: GetChildPresenceDetectionState
    getMediaNowPlayingState: GetMediaNowPlayingState
    getMediaPlaybackProgress: GetMediaPlaybackProgress
    getMediaVolumeState: GetMediaVolumeState
    getMediaAuthorizationState: GetMediaAuthorizationState
    getDisplayState: GetDisplayState
    getMediaLoginState: GetMediaLoginState
    getKeepOnAccessoryPortsState: GetKeepOnAccessoryPortsState
    getArcadeState: GetArcadeState
    getMobileAppNotifyState: GetMobileAppNotifyState
    def __init__(self, getGuiSettings: _Optional[_Union[GetGuiSettings, _Mapping]] = ..., getChargeState: _Optional[_Union[GetChargeState, _Mapping]] = ..., getClimateState: _Optional[_Union[GetClimateState, _Mapping]] = ..., getDriveState: _Optional[_Union[GetDriveState, _Mapping]] = ..., getLegacyVehicleState: _Optional[_Union[GetLegacyVehicleState, _Mapping]] = ..., getVehicleConfig: _Optional[_Union[GetVehicleConfig, _Mapping]] = ..., getLocationState: _Optional[_Union[GetLocationState, _Mapping]] = ..., getClosuresState: _Optional[_Union[GetClosuresState, _Mapping]] = ..., getParkedAccessoryState: _Optional[_Union[GetParkedAccessoryState, _Mapping]] = ..., getChargeScheduleState: _Optional[_Union[GetChargeScheduleState, _Mapping]] = ..., getPreconditioningScheduleState: _Optional[_Union[GetPreconditioningScheduleState, _Mapping]] = ..., getSohState: _Optional[_Union[GetSohState, _Mapping]] = ..., getVehicleDetailState: _Optional[_Union[GetVehicleDetailState, _Mapping]] = ..., getTirePressureState: _Optional[_Union[GetTirePressureState, _Mapping]] = ..., getMediaState: _Optional[_Union[GetMediaState, _Mapping]] = ..., getMediaDetailState: _Optional[_Union[GetMediaDetailState, _Mapping]] = ..., getSoftwareUpdateState: _Optional[_Union[GetSoftwareUpdateState, _Mapping]] = ..., getVehicleState: _Optional[_Union[GetVehicleState, _Mapping]] = ..., getParentalControlsState: _Optional[_Union[GetParentalControlsState, _Mapping]] = ..., getAlertState: _Optional[_Union[GetAlertState, _Mapping]] = ..., getLightShowState: _Optional[_Union[GetLightShowState, _Mapping]] = ..., getVehicleImageState: _Optional[_Union[GetVehicleImageState, _Mapping]] = ..., getSuspensionState: _Optional[_Union[GetSuspensionState, _Mapping]] = ..., getChildPresenceDetectionState: _Optional[_Union[GetChildPresenceDetectionState, _Mapping]] = ..., getMediaNowPlayingState: _Optional[_Union[GetMediaNowPlayingState, _Mapping]] = ..., getMediaPlaybackProgress: _Optional[_Union[GetMediaPlaybackProgress, _Mapping]] = ..., getMediaVolumeState: _Optional[_Union[GetMediaVolumeState, _Mapping]] = ..., getMediaAuthorizationState: _Optional[_Union[GetMediaAuthorizationState, _Mapping]] = ..., getDisplayState: _Optional[_Union[GetDisplayState, _Mapping]] = ..., getMediaLoginState: _Optional[_Union[GetMediaLoginState, _Mapping]] = ..., getKeepOnAccessoryPortsState: _Optional[_Union[GetKeepOnAccessoryPortsState, _Mapping]] = ..., getArcadeState: _Optional[_Union[GetArcadeState, _Mapping]] = ..., getMobileAppNotifyState: _Optional[_Union[GetMobileAppNotifyState, _Mapping]] = ...) -> None: ...

class GetGuiSettings(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetKeepOnAccessoryPortsState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLegacyVehicleState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetVehicleConfig(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSohState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetVehicleDetailState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetParkedAccessoryState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetVehicleState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetAlertState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLightShowState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetVehicleImageState(_message.Message):
    __slots__ = ("imageRequests",)
    IMAGEREQUESTS_FIELD_NUMBER: _ClassVar[int]
    imageRequests: _containers.RepeatedCompositeFieldContainer[VehicleImageRequest]
    def __init__(self, imageRequests: _Optional[_Iterable[_Union[VehicleImageRequest, _Mapping]]] = ...) -> None: ...

class GetSuspensionState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetChildPresenceDetectionState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetDisplayState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaNowPlayingState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaPlaybackProgress(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaVolumeState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaAuthorizationState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaLoginState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetArcadeState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMobileAppNotifyState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleImageDataChunkRequest(_message.Message):
    __slots__ = ("chunk_offset", "chunk_size")
    CHUNK_OFFSET_FIELD_NUMBER: _ClassVar[int]
    CHUNK_SIZE_FIELD_NUMBER: _ClassVar[int]
    chunk_offset: int
    chunk_size: int
    def __init__(self, chunk_offset: _Optional[int] = ..., chunk_size: _Optional[int] = ...) -> None: ...

class VehicleImageRequest(_message.Message):
    __slots__ = ("dataType", "imageType", "chunkRequest")
    class Type(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ID: _ClassVar[VehicleImageRequest.Type]
        DATA: _ClassVar[VehicleImageRequest.Type]
    ID: VehicleImageRequest.Type
    DATA: VehicleImageRequest.Type
    DATATYPE_FIELD_NUMBER: _ClassVar[int]
    IMAGETYPE_FIELD_NUMBER: _ClassVar[int]
    CHUNKREQUEST_FIELD_NUMBER: _ClassVar[int]
    dataType: VehicleImageRequest.Type
    imageType: _vehicle_pb2.VehicleImageStateType
    chunkRequest: VehicleImageDataChunkRequest
    def __init__(self, dataType: _Optional[_Union[VehicleImageRequest.Type, str]] = ..., imageType: _Optional[_Union[_vehicle_pb2.VehicleImageStateType, str]] = ..., chunkRequest: _Optional[_Union[VehicleImageDataChunkRequest, _Mapping]] = ...) -> None: ...

class MobileImageUploadParams(_message.Message):
    __slots__ = ("imageType", "widthPx", "heightPx", "mimeType")
    IMAGETYPE_FIELD_NUMBER: _ClassVar[int]
    WIDTHPX_FIELD_NUMBER: _ClassVar[int]
    HEIGHTPX_FIELD_NUMBER: _ClassVar[int]
    MIMETYPE_FIELD_NUMBER: _ClassVar[int]
    imageType: _vehicle_pb2.VehicleImageStateType
    widthPx: int
    heightPx: int
    mimeType: str
    def __init__(self, imageType: _Optional[_Union[_vehicle_pb2.VehicleImageStateType, str]] = ..., widthPx: _Optional[int] = ..., heightPx: _Optional[int] = ..., mimeType: _Optional[str] = ...) -> None: ...

class MobileUploadParams(_message.Message):
    __slots__ = ("totalSize", "contentSha256")
    TOTALSIZE_FIELD_NUMBER: _ClassVar[int]
    CONTENTSHA256_FIELD_NUMBER: _ClassVar[int]
    totalSize: int
    contentSha256: bytes
    def __init__(self, totalSize: _Optional[int] = ..., contentSha256: _Optional[bytes] = ...) -> None: ...

class PrepareMobileUploadAction(_message.Message):
    __slots__ = ("uploadParams", "imageParams", "apply", "overwriteOldestIfFull")
    UPLOADPARAMS_FIELD_NUMBER: _ClassVar[int]
    IMAGEPARAMS_FIELD_NUMBER: _ClassVar[int]
    APPLY_FIELD_NUMBER: _ClassVar[int]
    OVERWRITEOLDESTIFFULL_FIELD_NUMBER: _ClassVar[int]
    uploadParams: MobileUploadParams
    imageParams: MobileImageUploadParams
    apply: bool
    overwriteOldestIfFull: bool
    def __init__(self, uploadParams: _Optional[_Union[MobileUploadParams, _Mapping]] = ..., imageParams: _Optional[_Union[MobileImageUploadParams, _Mapping]] = ..., apply: _Optional[bool] = ..., overwriteOldestIfFull: _Optional[bool] = ...) -> None: ...

class PrepareMobileUploadResponse(_message.Message):
    __slots__ = ("status", "uploadId", "maxChunkSize")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OK: _ClassVar[PrepareMobileUploadResponse.Status]
        SIZE_EXCEEDED: _ClassVar[PrepareMobileUploadResponse.Status]
        INVALID_FORMAT: _ClassVar[PrepareMobileUploadResponse.Status]
        INVALID_DIMENSIONS: _ClassVar[PrepareMobileUploadResponse.Status]
        UNSUPPORTED_ASSET_TYPE: _ClassVar[PrepareMobileUploadResponse.Status]
        OUT_OF_SPACE: _ClassVar[PrepareMobileUploadResponse.Status]
        ALREADY_EXISTS: _ClassVar[PrepareMobileUploadResponse.Status]
        INTERNAL_ERROR: _ClassVar[PrepareMobileUploadResponse.Status]
        UPLOAD_CAP_REACHED: _ClassVar[PrepareMobileUploadResponse.Status]
        INVALID_REQUEST: _ClassVar[PrepareMobileUploadResponse.Status]
        UPLOAD_IN_PROGRESS: _ClassVar[PrepareMobileUploadResponse.Status]
    OK: PrepareMobileUploadResponse.Status
    SIZE_EXCEEDED: PrepareMobileUploadResponse.Status
    INVALID_FORMAT: PrepareMobileUploadResponse.Status
    INVALID_DIMENSIONS: PrepareMobileUploadResponse.Status
    UNSUPPORTED_ASSET_TYPE: PrepareMobileUploadResponse.Status
    OUT_OF_SPACE: PrepareMobileUploadResponse.Status
    ALREADY_EXISTS: PrepareMobileUploadResponse.Status
    INTERNAL_ERROR: PrepareMobileUploadResponse.Status
    UPLOAD_CAP_REACHED: PrepareMobileUploadResponse.Status
    INVALID_REQUEST: PrepareMobileUploadResponse.Status
    UPLOAD_IN_PROGRESS: PrepareMobileUploadResponse.Status
    STATUS_FIELD_NUMBER: _ClassVar[int]
    UPLOADID_FIELD_NUMBER: _ClassVar[int]
    MAXCHUNKSIZE_FIELD_NUMBER: _ClassVar[int]
    status: PrepareMobileUploadResponse.Status
    uploadId: str
    maxChunkSize: int
    def __init__(self, status: _Optional[_Union[PrepareMobileUploadResponse.Status, str]] = ..., uploadId: _Optional[str] = ..., maxChunkSize: _Optional[int] = ...) -> None: ...

class PutMobileUploadChunkAction(_message.Message):
    __slots__ = ("uploadId", "chunkOffset", "chunkData")
    UPLOADID_FIELD_NUMBER: _ClassVar[int]
    CHUNKOFFSET_FIELD_NUMBER: _ClassVar[int]
    CHUNKDATA_FIELD_NUMBER: _ClassVar[int]
    uploadId: str
    chunkOffset: int
    chunkData: bytes
    def __init__(self, uploadId: _Optional[str] = ..., chunkOffset: _Optional[int] = ..., chunkData: _Optional[bytes] = ...) -> None: ...

class PutMobileUploadChunkResponse(_message.Message):
    __slots__ = ("status", "resourceId")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OK: _ClassVar[PutMobileUploadChunkResponse.Status]
        COMPLETE: _ClassVar[PutMobileUploadChunkResponse.Status]
        UNKNOWN_UPLOAD: _ClassVar[PutMobileUploadChunkResponse.Status]
        OUT_OF_ORDER: _ClassVar[PutMobileUploadChunkResponse.Status]
        SIZE_EXCEEDED: _ClassVar[PutMobileUploadChunkResponse.Status]
        HASH_MISMATCH: _ClassVar[PutMobileUploadChunkResponse.Status]
        INVALID_FORMAT: _ClassVar[PutMobileUploadChunkResponse.Status]
        INVALID_DIMENSIONS: _ClassVar[PutMobileUploadChunkResponse.Status]
        INTERNAL_ERROR: _ClassVar[PutMobileUploadChunkResponse.Status]
    OK: PutMobileUploadChunkResponse.Status
    COMPLETE: PutMobileUploadChunkResponse.Status
    UNKNOWN_UPLOAD: PutMobileUploadChunkResponse.Status
    OUT_OF_ORDER: PutMobileUploadChunkResponse.Status
    SIZE_EXCEEDED: PutMobileUploadChunkResponse.Status
    HASH_MISMATCH: PutMobileUploadChunkResponse.Status
    INVALID_FORMAT: PutMobileUploadChunkResponse.Status
    INVALID_DIMENSIONS: PutMobileUploadChunkResponse.Status
    INTERNAL_ERROR: PutMobileUploadChunkResponse.Status
    STATUS_FIELD_NUMBER: _ClassVar[int]
    RESOURCEID_FIELD_NUMBER: _ClassVar[int]
    status: PutMobileUploadChunkResponse.Status
    resourceId: bytes
    def __init__(self, status: _Optional[_Union[PutMobileUploadChunkResponse.Status, str]] = ..., resourceId: _Optional[bytes] = ...) -> None: ...

class DogModeLiveActivityData(_message.Message):
    __slots__ = ("disabledReason", "interiorImage", "vin", "timestamp", "insideTemperatureCelsius", "faultState", "temperatureUnit", "batteryLevel")
    class DisabledReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        REASON_UNKNOWN: _ClassVar[DogModeLiveActivityData.DisabledReason]
        REASON_NO_PREMIUM_CONNECTIVITY: _ClassVar[DogModeLiveActivityData.DisabledReason]
        REASON_TOGGLE_OFF: _ClassVar[DogModeLiveActivityData.DisabledReason]
        REASON_DISALLOWED_COUNTRY: _ClassVar[DogModeLiveActivityData.DisabledReason]
    REASON_UNKNOWN: DogModeLiveActivityData.DisabledReason
    REASON_NO_PREMIUM_CONNECTIVITY: DogModeLiveActivityData.DisabledReason
    REASON_TOGGLE_OFF: DogModeLiveActivityData.DisabledReason
    REASON_DISALLOWED_COUNTRY: DogModeLiveActivityData.DisabledReason
    class DogModeImageData(_message.Message):
        __slots__ = ("wrappedKey", "image")
        WRAPPEDKEY_FIELD_NUMBER: _ClassVar[int]
        IMAGE_FIELD_NUMBER: _ClassVar[int]
        wrappedKey: bytes
        image: bytes
        def __init__(self, wrappedKey: _Optional[bytes] = ..., image: _Optional[bytes] = ...) -> None: ...
    DISABLEDREASON_FIELD_NUMBER: _ClassVar[int]
    INTERIORIMAGE_FIELD_NUMBER: _ClassVar[int]
    VIN_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    INSIDETEMPERATURECELSIUS_FIELD_NUMBER: _ClassVar[int]
    FAULTSTATE_FIELD_NUMBER: _ClassVar[int]
    TEMPERATUREUNIT_FIELD_NUMBER: _ClassVar[int]
    BATTERYLEVEL_FIELD_NUMBER: _ClassVar[int]
    disabledReason: DogModeLiveActivityData.DisabledReason
    interiorImage: DogModeLiveActivityData.DogModeImageData
    vin: str
    timestamp: _timestamp_pb2.Timestamp
    insideTemperatureCelsius: float
    faultState: _vehicle_pb2.ClimateState.DogModeState
    temperatureUnit: SetTemperatureUnitAction.Unit
    batteryLevel: float
    def __init__(self, disabledReason: _Optional[_Union[DogModeLiveActivityData.DisabledReason, str]] = ..., interiorImage: _Optional[_Union[DogModeLiveActivityData.DogModeImageData, _Mapping]] = ..., vin: _Optional[str] = ..., timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., insideTemperatureCelsius: _Optional[float] = ..., faultState: _Optional[_Union[_vehicle_pb2.ClimateState.DogModeState, str]] = ..., temperatureUnit: _Optional[_Union[SetTemperatureUnitAction.Unit, str]] = ..., batteryLevel: _Optional[float] = ...) -> None: ...

class GetTirePressureState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetMediaDetailState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSoftwareUpdateState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetChargeState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetClimateState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetDriveState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLocationState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetClosuresState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetChargeScheduleState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPreconditioningScheduleState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetParentalControlsState(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EraseUserDataAction(_message.Message):
    __slots__ = ("reason", "trigger_on_park")
    REASON_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_ON_PARK_FIELD_NUMBER: _ClassVar[int]
    reason: str
    trigger_on_park: bool
    def __init__(self, reason: _Optional[str] = ..., trigger_on_park: _Optional[bool] = ...) -> None: ...

class Response(_message.Message):
    __slots__ = ("actionStatus", "vehicleData", "getSessionInfoResponse", "streamMessage", "getNearbyChargingSites", "vehicleDataSubscriptionResponse", "vitalsSubscriptionResponse", "ping", "piiKeyResponse", "pseudonymSyncResponse", "getRateTariffResponse", "navigationRouteResponse", "getManagedChargingSitesResponse", "getChargeOnSolarFeatureResponse", "addManagedChargingSiteResponse", "getMessagesResponse", "getLocalProfilesResponse", "keysInfoResponse", "bandwidthTestResponse", "mediaSearchResponse", "getUpNextQueueResponse", "mediaLoginUrlResponse", "prepareMobileUploadResponse", "putMobileUploadChunkResponse", "gamepadConnectResponse", "gamepadHeartbeat", "gamepadRumble", "appCatalogResponse", "appStatusesResponse")
    ACTIONSTATUS_FIELD_NUMBER: _ClassVar[int]
    VEHICLEDATA_FIELD_NUMBER: _ClassVar[int]
    GETSESSIONINFORESPONSE_FIELD_NUMBER: _ClassVar[int]
    STREAMMESSAGE_FIELD_NUMBER: _ClassVar[int]
    GETNEARBYCHARGINGSITES_FIELD_NUMBER: _ClassVar[int]
    VEHICLEDATASUBSCRIPTIONRESPONSE_FIELD_NUMBER: _ClassVar[int]
    VITALSSUBSCRIPTIONRESPONSE_FIELD_NUMBER: _ClassVar[int]
    PING_FIELD_NUMBER: _ClassVar[int]
    PIIKEYRESPONSE_FIELD_NUMBER: _ClassVar[int]
    PSEUDONYMSYNCRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETRATETARIFFRESPONSE_FIELD_NUMBER: _ClassVar[int]
    NAVIGATIONROUTERESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETMANAGEDCHARGINGSITESRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETCHARGEONSOLARFEATURERESPONSE_FIELD_NUMBER: _ClassVar[int]
    ADDMANAGEDCHARGINGSITERESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETMESSAGESRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETLOCALPROFILESRESPONSE_FIELD_NUMBER: _ClassVar[int]
    KEYSINFORESPONSE_FIELD_NUMBER: _ClassVar[int]
    BANDWIDTHTESTRESPONSE_FIELD_NUMBER: _ClassVar[int]
    MEDIASEARCHRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GETUPNEXTQUEUERESPONSE_FIELD_NUMBER: _ClassVar[int]
    MEDIALOGINURLRESPONSE_FIELD_NUMBER: _ClassVar[int]
    PREPAREMOBILEUPLOADRESPONSE_FIELD_NUMBER: _ClassVar[int]
    PUTMOBILEUPLOADCHUNKRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GAMEPADCONNECTRESPONSE_FIELD_NUMBER: _ClassVar[int]
    GAMEPADHEARTBEAT_FIELD_NUMBER: _ClassVar[int]
    GAMEPADRUMBLE_FIELD_NUMBER: _ClassVar[int]
    APPCATALOGRESPONSE_FIELD_NUMBER: _ClassVar[int]
    APPSTATUSESRESPONSE_FIELD_NUMBER: _ClassVar[int]
    actionStatus: ActionStatus
    vehicleData: _vehicle_pb2.VehicleData
    getSessionInfoResponse: _signatures_pb2.SessionInfo
    streamMessage: StreamMessage
    getNearbyChargingSites: NearbyChargingSites
    vehicleDataSubscriptionResponse: VehicleDataSubscriptionResponse
    vitalsSubscriptionResponse: VitalsSubscriptionResponse
    ping: Ping
    piiKeyResponse: PiiKeyResponse
    pseudonymSyncResponse: PseudonymSyncResponse
    getRateTariffResponse: GetRateTariffResponse
    navigationRouteResponse: NavigationRouteResponse
    getManagedChargingSitesResponse: GetManagedChargingSitesResponse
    getChargeOnSolarFeatureResponse: GetChargeOnSolarFeatureResponse
    addManagedChargingSiteResponse: AddManagedChargingSiteResponse
    getMessagesResponse: GetMessagesResponse
    getLocalProfilesResponse: GetLocalProfilesResponse
    keysInfoResponse: KeysInfoResponse
    bandwidthTestResponse: BandwidthTestResponse
    mediaSearchResponse: MediaSearchResponse
    getUpNextQueueResponse: GetUpNextQueueResponse
    mediaLoginUrlResponse: MediaLoginUrlResponse
    prepareMobileUploadResponse: PrepareMobileUploadResponse
    putMobileUploadChunkResponse: PutMobileUploadChunkResponse
    gamepadConnectResponse: GamepadConnectResponse
    gamepadHeartbeat: GamepadHeartbeat
    gamepadRumble: GamepadRumble
    appCatalogResponse: AppCatalogResponse
    appStatusesResponse: AppStatusesResponse
    def __init__(self, actionStatus: _Optional[_Union[ActionStatus, _Mapping]] = ..., vehicleData: _Optional[_Union[_vehicle_pb2.VehicleData, _Mapping]] = ..., getSessionInfoResponse: _Optional[_Union[_signatures_pb2.SessionInfo, _Mapping]] = ..., streamMessage: _Optional[_Union[StreamMessage, _Mapping]] = ..., getNearbyChargingSites: _Optional[_Union[NearbyChargingSites, _Mapping]] = ..., vehicleDataSubscriptionResponse: _Optional[_Union[VehicleDataSubscriptionResponse, _Mapping]] = ..., vitalsSubscriptionResponse: _Optional[_Union[VitalsSubscriptionResponse, _Mapping]] = ..., ping: _Optional[_Union[Ping, _Mapping]] = ..., piiKeyResponse: _Optional[_Union[PiiKeyResponse, _Mapping]] = ..., pseudonymSyncResponse: _Optional[_Union[PseudonymSyncResponse, _Mapping]] = ..., getRateTariffResponse: _Optional[_Union[GetRateTariffResponse, _Mapping]] = ..., navigationRouteResponse: _Optional[_Union[NavigationRouteResponse, _Mapping]] = ..., getManagedChargingSitesResponse: _Optional[_Union[GetManagedChargingSitesResponse, _Mapping]] = ..., getChargeOnSolarFeatureResponse: _Optional[_Union[GetChargeOnSolarFeatureResponse, _Mapping]] = ..., addManagedChargingSiteResponse: _Optional[_Union[AddManagedChargingSiteResponse, _Mapping]] = ..., getMessagesResponse: _Optional[_Union[GetMessagesResponse, _Mapping]] = ..., getLocalProfilesResponse: _Optional[_Union[GetLocalProfilesResponse, _Mapping]] = ..., keysInfoResponse: _Optional[_Union[KeysInfoResponse, _Mapping]] = ..., bandwidthTestResponse: _Optional[_Union[BandwidthTestResponse, _Mapping]] = ..., mediaSearchResponse: _Optional[_Union[MediaSearchResponse, _Mapping]] = ..., getUpNextQueueResponse: _Optional[_Union[GetUpNextQueueResponse, _Mapping]] = ..., mediaLoginUrlResponse: _Optional[_Union[MediaLoginUrlResponse, _Mapping]] = ..., prepareMobileUploadResponse: _Optional[_Union[PrepareMobileUploadResponse, _Mapping]] = ..., putMobileUploadChunkResponse: _Optional[_Union[PutMobileUploadChunkResponse, _Mapping]] = ..., gamepadConnectResponse: _Optional[_Union[GamepadConnectResponse, _Mapping]] = ..., gamepadHeartbeat: _Optional[_Union[GamepadHeartbeat, _Mapping]] = ..., gamepadRumble: _Optional[_Union[GamepadRumble, _Mapping]] = ..., appCatalogResponse: _Optional[_Union[AppCatalogResponse, _Mapping]] = ..., appStatusesResponse: _Optional[_Union[AppStatusesResponse, _Mapping]] = ...) -> None: ...

class VehicleDataSubscriptionResponse(_message.Message):
    __slots__ = ("error", "pii_key_response")
    ERROR_FIELD_NUMBER: _ClassVar[int]
    PII_KEY_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    error: str
    pii_key_response: PiiKeyResponse
    def __init__(self, error: _Optional[str] = ..., pii_key_response: _Optional[_Union[PiiKeyResponse, _Mapping]] = ...) -> None: ...

class VitalsSubscriptionResponse(_message.Message):
    __slots__ = ("session_id", "error")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    error: str
    def __init__(self, session_id: _Optional[int] = ..., error: _Optional[str] = ...) -> None: ...

class PiiKeyResponse(_message.Message):
    __slots__ = ("encrypted_pii_key", "pii_key_expiration", "subscriber_public_key_expiration")
    ENCRYPTED_PII_KEY_FIELD_NUMBER: _ClassVar[int]
    PII_KEY_EXPIRATION_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBER_PUBLIC_KEY_EXPIRATION_FIELD_NUMBER: _ClassVar[int]
    encrypted_pii_key: bytes
    pii_key_expiration: _timestamp_pb2.Timestamp
    subscriber_public_key_expiration: _timestamp_pb2.Timestamp
    def __init__(self, encrypted_pii_key: _Optional[bytes] = ..., pii_key_expiration: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., subscriber_public_key_expiration: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PseudonymSyncResponse(_message.Message):
    __slots__ = ("pseudonym",)
    PSEUDONYM_FIELD_NUMBER: _ClassVar[int]
    pseudonym: str
    def __init__(self, pseudonym: _Optional[str] = ...) -> None: ...

class NavigationRouteResponse(_message.Message):
    __slots__ = ("route", "traffic_detail")
    class TrafficStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        TS_NO_DATA: _ClassVar[NavigationRouteResponse.TrafficStatus]
        TS_LIGHT: _ClassVar[NavigationRouteResponse.TrafficStatus]
        TS_MODERATE: _ClassVar[NavigationRouteResponse.TrafficStatus]
        TS_CONGESTION: _ClassVar[NavigationRouteResponse.TrafficStatus]
        TS_SEVERE_CONGESTION: _ClassVar[NavigationRouteResponse.TrafficStatus]
    TS_NO_DATA: NavigationRouteResponse.TrafficStatus
    TS_LIGHT: NavigationRouteResponse.TrafficStatus
    TS_MODERATE: NavigationRouteResponse.TrafficStatus
    TS_CONGESTION: NavigationRouteResponse.TrafficStatus
    TS_SEVERE_CONGESTION: NavigationRouteResponse.TrafficStatus
    class TrafficDetail(_message.Message):
        __slots__ = ("offset_to_dest", "traffic_status")
        OFFSET_TO_DEST_FIELD_NUMBER: _ClassVar[int]
        TRAFFIC_STATUS_FIELD_NUMBER: _ClassVar[int]
        offset_to_dest: float
        traffic_status: NavigationRouteResponse.TrafficStatus
        def __init__(self, offset_to_dest: _Optional[float] = ..., traffic_status: _Optional[_Union[NavigationRouteResponse.TrafficStatus, str]] = ...) -> None: ...
    ROUTE_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_DETAIL_FIELD_NUMBER: _ClassVar[int]
    route: str
    traffic_detail: _containers.RepeatedCompositeFieldContainer[NavigationRouteResponse.TrafficDetail]
    def __init__(self, route: _Optional[str] = ..., traffic_detail: _Optional[_Iterable[_Union[NavigationRouteResponse.TrafficDetail, _Mapping]]] = ...) -> None: ...

class GetManagedChargingSitesResponse(_message.Message):
    __slots__ = ("sites",)
    SITES_FIELD_NUMBER: _ClassVar[int]
    sites: _containers.RepeatedCompositeFieldContainer[ManagedChargingSite]
    def __init__(self, sites: _Optional[_Iterable[_Union[ManagedChargingSite, _Mapping]]] = ...) -> None: ...

class ManagedChargingSiteAddedOrUpdated(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ExistingManagedChargingSiteNearby(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AddManagedChargingSiteResponse(_message.Message):
    __slots__ = ("added_or_updated", "existing_site_nearby")
    ADDED_OR_UPDATED_FIELD_NUMBER: _ClassVar[int]
    EXISTING_SITE_NEARBY_FIELD_NUMBER: _ClassVar[int]
    added_or_updated: ManagedChargingSiteAddedOrUpdated
    existing_site_nearby: ExistingManagedChargingSiteNearby
    def __init__(self, added_or_updated: _Optional[_Union[ManagedChargingSiteAddedOrUpdated, _Mapping]] = ..., existing_site_nearby: _Optional[_Union[ExistingManagedChargingSiteNearby, _Mapping]] = ...) -> None: ...

class RequestTeslaAuthCommand(_message.Message):
    __slots__ = ("client_id", "scope", "return_scoped_token")
    CLIENT_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    RETURN_SCOPED_TOKEN_FIELD_NUMBER: _ClassVar[int]
    client_id: str
    scope: str
    return_scoped_token: bool
    def __init__(self, client_id: _Optional[str] = ..., scope: _Optional[str] = ..., return_scoped_token: _Optional[bool] = ...) -> None: ...

class MobileAppMessage(_message.Message):
    __slots__ = ("request_tesla_auth_command",)
    REQUEST_TESLA_AUTH_COMMAND_FIELD_NUMBER: _ClassVar[int]
    request_tesla_auth_command: RequestTeslaAuthCommand
    def __init__(self, request_tesla_auth_command: _Optional[_Union[RequestTeslaAuthCommand, _Mapping]] = ...) -> None: ...

class GetMessagesResponse(_message.Message):
    __slots__ = ("mobile_app_messages",)
    MOBILE_APP_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    mobile_app_messages: _containers.RepeatedCompositeFieldContainer[MobileAppMessage]
    def __init__(self, mobile_app_messages: _Optional[_Iterable[_Union[MobileAppMessage, _Mapping]]] = ...) -> None: ...

class Profile(_message.Message):
    __slots__ = ("uuid", "name")
    UUID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    uuid: str
    name: str
    def __init__(self, uuid: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class GetLocalProfilesResponse(_message.Message):
    __slots__ = ("profiles",)
    PROFILES_FIELD_NUMBER: _ClassVar[int]
    profiles: _containers.RepeatedCompositeFieldContainer[Profile]
    def __init__(self, profiles: _Optional[_Iterable[_Union[Profile, _Mapping]]] = ...) -> None: ...

class KeyInfo(_message.Message):
    __slots__ = ("name", "model", "public_key", "last_seen", "role", "form_factor")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
    LAST_SEEN_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    FORM_FACTOR_FIELD_NUMBER: _ClassVar[int]
    name: str
    model: str
    public_key: bytes
    last_seen: _timestamp_pb2.Timestamp
    role: _keys_pb2.Role
    form_factor: _vcsec_pb2.KeyFormFactor
    def __init__(self, name: _Optional[str] = ..., model: _Optional[str] = ..., public_key: _Optional[bytes] = ..., last_seen: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., role: _Optional[_Union[_keys_pb2.Role, str]] = ..., form_factor: _Optional[_Union[_vcsec_pb2.KeyFormFactor, str]] = ...) -> None: ...

class KeysInfoResponse(_message.Message):
    __slots__ = ("keys_info",)
    KEYS_INFO_FIELD_NUMBER: _ClassVar[int]
    keys_info: _containers.RepeatedCompositeFieldContainer[KeyInfo]
    def __init__(self, keys_info: _Optional[_Iterable[_Union[KeyInfo, _Mapping]]] = ...) -> None: ...

class BandwidthTestResponse(_message.Message):
    __slots__ = ("data", "requested_size")
    DATA_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_SIZE_FIELD_NUMBER: _ClassVar[int]
    data: bytes
    requested_size: int
    def __init__(self, data: _Optional[bytes] = ..., requested_size: _Optional[int] = ...) -> None: ...

class GetRateTariffResponse(_message.Message):
    __slots__ = ("tariff_document", "seasons", "tariff")
    TARIFF_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    SEASONS_FIELD_NUMBER: _ClassVar[int]
    TARIFF_FIELD_NUMBER: _ClassVar[int]
    tariff_document: SetRateTariffRequest
    seasons: SetRateTariffRequest.Seasons
    tariff: SetRateTariffRequest.Tariff
    def __init__(self, tariff_document: _Optional[_Union[SetRateTariffRequest, _Mapping]] = ..., seasons: _Optional[_Union[SetRateTariffRequest.Seasons, _Mapping]] = ..., tariff: _Optional[_Union[SetRateTariffRequest.Tariff, _Mapping]] = ...) -> None: ...

class ActionStatus(_message.Message):
    __slots__ = ("result", "result_reason")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    RESULT_REASON_FIELD_NUMBER: _ClassVar[int]
    result: OperationStatus_E
    result_reason: ResultReason
    def __init__(self, result: _Optional[_Union[OperationStatus_E, str]] = ..., result_reason: _Optional[_Union[ResultReason, _Mapping]] = ...) -> None: ...

class ResultReason(_message.Message):
    __slots__ = ("plain_text",)
    PLAIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    plain_text: str
    def __init__(self, plain_text: _Optional[str] = ...) -> None: ...

class EncryptedData(_message.Message):
    __slots__ = ("field_number", "ciphertext", "tag")
    FIELD_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CIPHERTEXT_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    field_number: int
    ciphertext: bytes
    tag: bytes
    def __init__(self, field_number: _Optional[int] = ..., ciphertext: _Optional[bytes] = ..., tag: _Optional[bytes] = ...) -> None: ...

class ChargingSetLimitAction(_message.Message):
    __slots__ = ("percent", "one_time")
    PERCENT_FIELD_NUMBER: _ClassVar[int]
    ONE_TIME_FIELD_NUMBER: _ClassVar[int]
    percent: int
    one_time: bool
    def __init__(self, percent: _Optional[int] = ..., one_time: _Optional[bool] = ...) -> None: ...

class ChargingStartStopAction(_message.Message):
    __slots__ = ("unknown", "start", "start_standard", "start_max_range", "stop")
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    START_STANDARD_FIELD_NUMBER: _ClassVar[int]
    START_MAX_RANGE_FIELD_NUMBER: _ClassVar[int]
    STOP_FIELD_NUMBER: _ClassVar[int]
    unknown: _common_pb2.Void
    start: _common_pb2.Void
    start_standard: _common_pb2.Void
    start_max_range: _common_pb2.Void
    stop: _common_pb2.Void
    def __init__(self, unknown: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., start: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., start_standard: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., start_max_range: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., stop: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...

class DrivingClearSpeedLimitPinAction(_message.Message):
    __slots__ = ("pin",)
    PIN_FIELD_NUMBER: _ClassVar[int]
    pin: str
    def __init__(self, pin: _Optional[str] = ...) -> None: ...

class DrivingSetSpeedLimitAction(_message.Message):
    __slots__ = ("limit_mph",)
    LIMIT_MPH_FIELD_NUMBER: _ClassVar[int]
    limit_mph: float
    def __init__(self, limit_mph: _Optional[float] = ...) -> None: ...

class DrivingSpeedLimitAction(_message.Message):
    __slots__ = ("activate", "pin")
    ACTIVATE_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    activate: bool
    pin: str
    def __init__(self, activate: _Optional[bool] = ..., pin: _Optional[str] = ...) -> None: ...

class HvacAutoAction(_message.Message):
    __slots__ = ("power_on", "manual_override")
    POWER_ON_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    power_on: bool
    manual_override: bool
    def __init__(self, power_on: _Optional[bool] = ..., manual_override: _Optional[bool] = ...) -> None: ...

class HvacSeatHeaterActions(_message.Message):
    __slots__ = ("hvacSeatHeaterAction",)
    class HvacSeatHeaterAction(_message.Message):
        __slots__ = ("SEAT_HEATER_UNKNOWN", "SEAT_HEATER_OFF", "SEAT_HEATER_LOW", "SEAT_HEATER_MED", "SEAT_HEATER_HIGH", "CAR_SEAT_UNKNOWN", "CAR_SEAT_FRONT_LEFT", "CAR_SEAT_FRONT_RIGHT", "CAR_SEAT_REAR_LEFT", "CAR_SEAT_REAR_LEFT_BACK", "CAR_SEAT_REAR_CENTER", "CAR_SEAT_REAR_RIGHT", "CAR_SEAT_REAR_RIGHT_BACK", "CAR_SEAT_THIRD_ROW_LEFT", "CAR_SEAT_THIRD_ROW_RIGHT")
        SEAT_HEATER_UNKNOWN_FIELD_NUMBER: _ClassVar[int]
        SEAT_HEATER_OFF_FIELD_NUMBER: _ClassVar[int]
        SEAT_HEATER_LOW_FIELD_NUMBER: _ClassVar[int]
        SEAT_HEATER_MED_FIELD_NUMBER: _ClassVar[int]
        SEAT_HEATER_HIGH_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_UNKNOWN_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_FRONT_LEFT_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_FRONT_RIGHT_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_REAR_LEFT_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_REAR_LEFT_BACK_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_REAR_CENTER_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_REAR_RIGHT_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_REAR_RIGHT_BACK_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_THIRD_ROW_LEFT_FIELD_NUMBER: _ClassVar[int]
        CAR_SEAT_THIRD_ROW_RIGHT_FIELD_NUMBER: _ClassVar[int]
        SEAT_HEATER_UNKNOWN: _common_pb2.Void
        SEAT_HEATER_OFF: _common_pb2.Void
        SEAT_HEATER_LOW: _common_pb2.Void
        SEAT_HEATER_MED: _common_pb2.Void
        SEAT_HEATER_HIGH: _common_pb2.Void
        CAR_SEAT_UNKNOWN: _common_pb2.Void
        CAR_SEAT_FRONT_LEFT: _common_pb2.Void
        CAR_SEAT_FRONT_RIGHT: _common_pb2.Void
        CAR_SEAT_REAR_LEFT: _common_pb2.Void
        CAR_SEAT_REAR_LEFT_BACK: _common_pb2.Void
        CAR_SEAT_REAR_CENTER: _common_pb2.Void
        CAR_SEAT_REAR_RIGHT: _common_pb2.Void
        CAR_SEAT_REAR_RIGHT_BACK: _common_pb2.Void
        CAR_SEAT_THIRD_ROW_LEFT: _common_pb2.Void
        CAR_SEAT_THIRD_ROW_RIGHT: _common_pb2.Void
        def __init__(self, SEAT_HEATER_UNKNOWN: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., SEAT_HEATER_OFF: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., SEAT_HEATER_LOW: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., SEAT_HEATER_MED: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., SEAT_HEATER_HIGH: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_UNKNOWN: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_FRONT_LEFT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_FRONT_RIGHT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_REAR_LEFT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_REAR_LEFT_BACK: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_REAR_CENTER: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_REAR_RIGHT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_REAR_RIGHT_BACK: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_THIRD_ROW_LEFT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., CAR_SEAT_THIRD_ROW_RIGHT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...
    HVACSEATHEATERACTION_FIELD_NUMBER: _ClassVar[int]
    hvacSeatHeaterAction: _containers.RepeatedCompositeFieldContainer[HvacSeatHeaterActions.HvacSeatHeaterAction]
    def __init__(self, hvacSeatHeaterAction: _Optional[_Iterable[_Union[HvacSeatHeaterActions.HvacSeatHeaterAction, _Mapping]]] = ...) -> None: ...

class HvacSeatCoolerActions(_message.Message):
    __slots__ = ("hvacSeatCoolerAction",)
    class HvacSeatCoolerLevel_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        HvacSeatCoolerLevel_Unknown: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerLevel_E]
        HvacSeatCoolerLevel_Off: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerLevel_E]
        HvacSeatCoolerLevel_Low: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerLevel_E]
        HvacSeatCoolerLevel_Med: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerLevel_E]
        HvacSeatCoolerLevel_High: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerLevel_E]
    HvacSeatCoolerLevel_Unknown: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
    HvacSeatCoolerLevel_Off: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
    HvacSeatCoolerLevel_Low: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
    HvacSeatCoolerLevel_Med: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
    HvacSeatCoolerLevel_High: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
    class HvacSeatCoolerPosition_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        HvacSeatCoolerPosition_Unknown: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerPosition_E]
        HvacSeatCoolerPosition_FrontLeft: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerPosition_E]
        HvacSeatCoolerPosition_FrontRight: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerPosition_E]
        HvacSeatCoolerPosition_SecondRowLeft: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerPosition_E]
        HvacSeatCoolerPosition_SecondRowRight: _ClassVar[HvacSeatCoolerActions.HvacSeatCoolerPosition_E]
    HvacSeatCoolerPosition_Unknown: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
    HvacSeatCoolerPosition_FrontLeft: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
    HvacSeatCoolerPosition_FrontRight: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
    HvacSeatCoolerPosition_SecondRowLeft: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
    HvacSeatCoolerPosition_SecondRowRight: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
    class HvacSeatCoolerAction(_message.Message):
        __slots__ = ("seat_cooler_level", "seat_position")
        SEAT_COOLER_LEVEL_FIELD_NUMBER: _ClassVar[int]
        SEAT_POSITION_FIELD_NUMBER: _ClassVar[int]
        seat_cooler_level: HvacSeatCoolerActions.HvacSeatCoolerLevel_E
        seat_position: HvacSeatCoolerActions.HvacSeatCoolerPosition_E
        def __init__(self, seat_cooler_level: _Optional[_Union[HvacSeatCoolerActions.HvacSeatCoolerLevel_E, str]] = ..., seat_position: _Optional[_Union[HvacSeatCoolerActions.HvacSeatCoolerPosition_E, str]] = ...) -> None: ...
    HVACSEATCOOLERACTION_FIELD_NUMBER: _ClassVar[int]
    hvacSeatCoolerAction: _containers.RepeatedCompositeFieldContainer[HvacSeatCoolerActions.HvacSeatCoolerAction]
    def __init__(self, hvacSeatCoolerAction: _Optional[_Iterable[_Union[HvacSeatCoolerActions.HvacSeatCoolerAction, _Mapping]]] = ...) -> None: ...

class HvacSetPreconditioningMaxAction(_message.Message):
    __slots__ = ("on", "manual_override", "manual_override_mode")
    class ManualOverrideMode_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DogMode: _ClassVar[HvacSetPreconditioningMaxAction.ManualOverrideMode_E]
        Soc: _ClassVar[HvacSetPreconditioningMaxAction.ManualOverrideMode_E]
        Doors: _ClassVar[HvacSetPreconditioningMaxAction.ManualOverrideMode_E]
    DogMode: HvacSetPreconditioningMaxAction.ManualOverrideMode_E
    Soc: HvacSetPreconditioningMaxAction.ManualOverrideMode_E
    Doors: HvacSetPreconditioningMaxAction.ManualOverrideMode_E
    ON_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_MODE_FIELD_NUMBER: _ClassVar[int]
    on: bool
    manual_override: bool
    manual_override_mode: _containers.RepeatedScalarFieldContainer[HvacSetPreconditioningMaxAction.ManualOverrideMode_E]
    def __init__(self, on: _Optional[bool] = ..., manual_override: _Optional[bool] = ..., manual_override_mode: _Optional[_Iterable[_Union[HvacSetPreconditioningMaxAction.ManualOverrideMode_E, str]]] = ...) -> None: ...

class HvacSteeringWheelHeaterAction(_message.Message):
    __slots__ = ("power_on",)
    POWER_ON_FIELD_NUMBER: _ClassVar[int]
    power_on: bool
    def __init__(self, power_on: _Optional[bool] = ...) -> None: ...

class HvacTemperatureAdjustmentAction(_message.Message):
    __slots__ = ("delta_celsius", "delta_percent", "absolute_celsius", "level", "hvac_temperature_zone", "driver_temp_celsius", "passenger_temp_celsius")
    class Temperature(_message.Message):
        __slots__ = ("TEMP_UNKNOWN", "TEMP_MIN", "TEMP_MAX")
        TEMP_UNKNOWN_FIELD_NUMBER: _ClassVar[int]
        TEMP_MIN_FIELD_NUMBER: _ClassVar[int]
        TEMP_MAX_FIELD_NUMBER: _ClassVar[int]
        TEMP_UNKNOWN: _common_pb2.Void
        TEMP_MIN: _common_pb2.Void
        TEMP_MAX: _common_pb2.Void
        def __init__(self, TEMP_UNKNOWN: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., TEMP_MIN: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., TEMP_MAX: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...
    class HvacTemperatureZone(_message.Message):
        __slots__ = ("TEMP_ZONE_UNKNOWN", "TEMP_ZONE_FRONT_LEFT", "TEMP_ZONE_FRONT_RIGHT", "TEMP_ZONE_REAR")
        TEMP_ZONE_UNKNOWN_FIELD_NUMBER: _ClassVar[int]
        TEMP_ZONE_FRONT_LEFT_FIELD_NUMBER: _ClassVar[int]
        TEMP_ZONE_FRONT_RIGHT_FIELD_NUMBER: _ClassVar[int]
        TEMP_ZONE_REAR_FIELD_NUMBER: _ClassVar[int]
        TEMP_ZONE_UNKNOWN: _common_pb2.Void
        TEMP_ZONE_FRONT_LEFT: _common_pb2.Void
        TEMP_ZONE_FRONT_RIGHT: _common_pb2.Void
        TEMP_ZONE_REAR: _common_pb2.Void
        def __init__(self, TEMP_ZONE_UNKNOWN: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., TEMP_ZONE_FRONT_LEFT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., TEMP_ZONE_FRONT_RIGHT: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., TEMP_ZONE_REAR: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...
    DELTA_CELSIUS_FIELD_NUMBER: _ClassVar[int]
    DELTA_PERCENT_FIELD_NUMBER: _ClassVar[int]
    ABSOLUTE_CELSIUS_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    HVAC_TEMPERATURE_ZONE_FIELD_NUMBER: _ClassVar[int]
    DRIVER_TEMP_CELSIUS_FIELD_NUMBER: _ClassVar[int]
    PASSENGER_TEMP_CELSIUS_FIELD_NUMBER: _ClassVar[int]
    delta_celsius: float
    delta_percent: int
    absolute_celsius: float
    level: HvacTemperatureAdjustmentAction.Temperature
    hvac_temperature_zone: _containers.RepeatedCompositeFieldContainer[HvacTemperatureAdjustmentAction.HvacTemperatureZone]
    driver_temp_celsius: float
    passenger_temp_celsius: float
    def __init__(self, delta_celsius: _Optional[float] = ..., delta_percent: _Optional[int] = ..., absolute_celsius: _Optional[float] = ..., level: _Optional[_Union[HvacTemperatureAdjustmentAction.Temperature, _Mapping]] = ..., hvac_temperature_zone: _Optional[_Iterable[_Union[HvacTemperatureAdjustmentAction.HvacTemperatureZone, _Mapping]]] = ..., driver_temp_celsius: _Optional[float] = ..., passenger_temp_celsius: _Optional[float] = ...) -> None: ...

class GetNearbyChargingSites(_message.Message):
    __slots__ = ("include_meta_data", "radius", "count")
    INCLUDE_META_DATA_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    include_meta_data: bool
    radius: int
    count: int
    def __init__(self, include_meta_data: _Optional[bool] = ..., radius: _Optional[int] = ..., count: _Optional[int] = ...) -> None: ...

class NearbyChargingSites(_message.Message):
    __slots__ = ("timestamp", "destination_charging", "superchargers", "congestion_sync_time_utc_secs")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_CHARGING_FIELD_NUMBER: _ClassVar[int]
    SUPERCHARGERS_FIELD_NUMBER: _ClassVar[int]
    CONGESTION_SYNC_TIME_UTC_SECS_FIELD_NUMBER: _ClassVar[int]
    timestamp: _timestamp_pb2.Timestamp
    destination_charging: _containers.RepeatedCompositeFieldContainer[DestinationCharging]
    superchargers: _containers.RepeatedCompositeFieldContainer[Superchargers]
    congestion_sync_time_utc_secs: int
    def __init__(self, timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., destination_charging: _Optional[_Iterable[_Union[DestinationCharging, _Mapping]]] = ..., superchargers: _Optional[_Iterable[_Union[Superchargers, _Mapping]]] = ..., congestion_sync_time_utc_secs: _Optional[int] = ...) -> None: ...

class DestinationCharging(_message.Message):
    __slots__ = ("id", "amenities", "city", "country", "distance_miles", "district", "location", "name", "postal_code", "state", "street_address", "within_range")
    ID_FIELD_NUMBER: _ClassVar[int]
    AMENITIES_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_MILES_FIELD_NUMBER: _ClassVar[int]
    DISTRICT_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    POSTAL_CODE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STREET_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    WITHIN_RANGE_FIELD_NUMBER: _ClassVar[int]
    id: int
    amenities: str
    city: str
    country: str
    distance_miles: float
    district: str
    location: _common_pb2.LatLong
    name: str
    postal_code: str
    state: str
    street_address: str
    within_range: bool
    def __init__(self, id: _Optional[int] = ..., amenities: _Optional[str] = ..., city: _Optional[str] = ..., country: _Optional[str] = ..., distance_miles: _Optional[float] = ..., district: _Optional[str] = ..., location: _Optional[_Union[_common_pb2.LatLong, _Mapping]] = ..., name: _Optional[str] = ..., postal_code: _Optional[str] = ..., state: _Optional[str] = ..., street_address: _Optional[str] = ..., within_range: _Optional[bool] = ...) -> None: ...

class Superchargers(_message.Message):
    __slots__ = ("id", "amenities", "available_stalls", "billing_info", "billing_time", "city", "country", "distance_miles", "district", "location", "name", "postal_code", "site_closed", "state", "street_address", "total_stalls", "within_range", "max_power_kw", "out_of_order_stalls_number", "out_of_order_stalls_names")
    ID_FIELD_NUMBER: _ClassVar[int]
    AMENITIES_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_STALLS_FIELD_NUMBER: _ClassVar[int]
    BILLING_INFO_FIELD_NUMBER: _ClassVar[int]
    BILLING_TIME_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_MILES_FIELD_NUMBER: _ClassVar[int]
    DISTRICT_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    POSTAL_CODE_FIELD_NUMBER: _ClassVar[int]
    SITE_CLOSED_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STREET_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_STALLS_FIELD_NUMBER: _ClassVar[int]
    WITHIN_RANGE_FIELD_NUMBER: _ClassVar[int]
    MAX_POWER_KW_FIELD_NUMBER: _ClassVar[int]
    OUT_OF_ORDER_STALLS_NUMBER_FIELD_NUMBER: _ClassVar[int]
    OUT_OF_ORDER_STALLS_NAMES_FIELD_NUMBER: _ClassVar[int]
    id: int
    amenities: str
    available_stalls: int
    billing_info: str
    billing_time: str
    city: str
    country: str
    distance_miles: float
    district: str
    location: _common_pb2.LatLong
    name: str
    postal_code: str
    site_closed: bool
    state: str
    street_address: str
    total_stalls: int
    within_range: bool
    max_power_kw: int
    out_of_order_stalls_number: int
    out_of_order_stalls_names: str
    def __init__(self, id: _Optional[int] = ..., amenities: _Optional[str] = ..., available_stalls: _Optional[int] = ..., billing_info: _Optional[str] = ..., billing_time: _Optional[str] = ..., city: _Optional[str] = ..., country: _Optional[str] = ..., distance_miles: _Optional[float] = ..., district: _Optional[str] = ..., location: _Optional[_Union[_common_pb2.LatLong, _Mapping]] = ..., name: _Optional[str] = ..., postal_code: _Optional[str] = ..., site_closed: _Optional[bool] = ..., state: _Optional[str] = ..., street_address: _Optional[str] = ..., total_stalls: _Optional[int] = ..., within_range: _Optional[bool] = ..., max_power_kw: _Optional[int] = ..., out_of_order_stalls_number: _Optional[int] = ..., out_of_order_stalls_names: _Optional[str] = ...) -> None: ...

class MediaPlayAction(_message.Message):
    __slots__ = ("media_playback_status",)
    MEDIA_PLAYBACK_STATUS_FIELD_NUMBER: _ClassVar[int]
    media_playback_status: _common_pb2.MediaPlaybackStatus
    def __init__(self, media_playback_status: _Optional[_Union[_common_pb2.MediaPlaybackStatus, str]] = ...) -> None: ...

class MediaUpdateVolume(_message.Message):
    __slots__ = ("volume_delta", "volume_absolute_float")
    VOLUME_DELTA_FIELD_NUMBER: _ClassVar[int]
    VOLUME_ABSOLUTE_FLOAT_FIELD_NUMBER: _ClassVar[int]
    volume_delta: int
    volume_absolute_float: float
    def __init__(self, volume_delta: _Optional[int] = ..., volume_absolute_float: _Optional[float] = ...) -> None: ...

class MediaNextFavorite(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MediaPreviousFavorite(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MediaNextTrack(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MediaPreviousTrack(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleControlCancelSoftwareUpdateAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleControlFlashLightsAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleControlHonkHornAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleControlResetValetPinAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VehicleControlScheduleSoftwareUpdateAction(_message.Message):
    __slots__ = ("offset_sec",)
    OFFSET_SEC_FIELD_NUMBER: _ClassVar[int]
    offset_sec: int
    def __init__(self, offset_sec: _Optional[int] = ...) -> None: ...

class VehicleControlSetSentryModeAction(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: _Optional[bool] = ...) -> None: ...

class VehicleControlSetValetModeAction(_message.Message):
    __slots__ = ("on", "password")
    ON_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    on: bool
    password: str
    def __init__(self, on: _Optional[bool] = ..., password: _Optional[str] = ...) -> None: ...

class VehicleControlSunroofOpenCloseAction(_message.Message):
    __slots__ = ("absolute_level", "delta_level", "vent", "close", "open")
    ABSOLUTE_LEVEL_FIELD_NUMBER: _ClassVar[int]
    DELTA_LEVEL_FIELD_NUMBER: _ClassVar[int]
    VENT_FIELD_NUMBER: _ClassVar[int]
    CLOSE_FIELD_NUMBER: _ClassVar[int]
    OPEN_FIELD_NUMBER: _ClassVar[int]
    absolute_level: int
    delta_level: int
    vent: _common_pb2.Void
    close: _common_pb2.Void
    open: _common_pb2.Void
    def __init__(self, absolute_level: _Optional[int] = ..., delta_level: _Optional[int] = ..., vent: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., close: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., open: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...

class VehicleControlTriggerHomelinkAction(_message.Message):
    __slots__ = ("location", "token")
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    location: _common_pb2.LatLong
    token: str
    def __init__(self, location: _Optional[_Union[_common_pb2.LatLong, _Mapping]] = ..., token: _Optional[str] = ...) -> None: ...

class VehicleControlWindowAction(_message.Message):
    __slots__ = ("unknown", "vent", "close")
    UNKNOWN_FIELD_NUMBER: _ClassVar[int]
    VENT_FIELD_NUMBER: _ClassVar[int]
    CLOSE_FIELD_NUMBER: _ClassVar[int]
    unknown: _common_pb2.Void
    vent: _common_pb2.Void
    close: _common_pb2.Void
    def __init__(self, unknown: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., vent: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., close: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...

class HvacBioweaponModeAction(_message.Message):
    __slots__ = ("on", "manual_override")
    ON_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    on: bool
    manual_override: bool
    def __init__(self, on: _Optional[bool] = ..., manual_override: _Optional[bool] = ...) -> None: ...

class AutoSeatClimateAction(_message.Message):
    __slots__ = ("carseat",)
    class AutoSeatPosition_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        AutoSeatPosition_Unknown: _ClassVar[AutoSeatClimateAction.AutoSeatPosition_E]
        AutoSeatPosition_FrontLeft: _ClassVar[AutoSeatClimateAction.AutoSeatPosition_E]
        AutoSeatPosition_FrontRight: _ClassVar[AutoSeatClimateAction.AutoSeatPosition_E]
    AutoSeatPosition_Unknown: AutoSeatClimateAction.AutoSeatPosition_E
    AutoSeatPosition_FrontLeft: AutoSeatClimateAction.AutoSeatPosition_E
    AutoSeatPosition_FrontRight: AutoSeatClimateAction.AutoSeatPosition_E
    class CarSeat(_message.Message):
        __slots__ = ("on", "seat_position")
        ON_FIELD_NUMBER: _ClassVar[int]
        SEAT_POSITION_FIELD_NUMBER: _ClassVar[int]
        on: bool
        seat_position: AutoSeatClimateAction.AutoSeatPosition_E
        def __init__(self, on: _Optional[bool] = ..., seat_position: _Optional[_Union[AutoSeatClimateAction.AutoSeatPosition_E, str]] = ...) -> None: ...
    CARSEAT_FIELD_NUMBER: _ClassVar[int]
    carseat: _containers.RepeatedCompositeFieldContainer[AutoSeatClimateAction.CarSeat]
    def __init__(self, carseat: _Optional[_Iterable[_Union[AutoSeatClimateAction.CarSeat, _Mapping]]] = ...) -> None: ...

class Ping(_message.Message):
    __slots__ = ("ping_id", "local_timestamp", "last_remote_timestamp")
    PING_ID_FIELD_NUMBER: _ClassVar[int]
    LOCAL_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LAST_REMOTE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ping_id: int
    local_timestamp: _timestamp_pb2.Timestamp
    last_remote_timestamp: _timestamp_pb2.Timestamp
    def __init__(self, ping_id: _Optional[int] = ..., local_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., last_remote_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ScheduledChargingAction(_message.Message):
    __slots__ = ("enabled", "charging_time")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    CHARGING_TIME_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    charging_time: int
    def __init__(self, enabled: _Optional[bool] = ..., charging_time: _Optional[int] = ...) -> None: ...

class ScheduledDepartureAction(_message.Message):
    __slots__ = ("enabled", "departure_time", "preconditioning_times", "off_peak_charging_times", "off_peak_hours_end_time")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    DEPARTURE_TIME_FIELD_NUMBER: _ClassVar[int]
    PRECONDITIONING_TIMES_FIELD_NUMBER: _ClassVar[int]
    OFF_PEAK_CHARGING_TIMES_FIELD_NUMBER: _ClassVar[int]
    OFF_PEAK_HOURS_END_TIME_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    departure_time: int
    preconditioning_times: _common_pb2.PreconditioningTimes
    off_peak_charging_times: _common_pb2.OffPeakChargingTimes
    off_peak_hours_end_time: int
    def __init__(self, enabled: _Optional[bool] = ..., departure_time: _Optional[int] = ..., preconditioning_times: _Optional[_Union[_common_pb2.PreconditioningTimes, _Mapping]] = ..., off_peak_charging_times: _Optional[_Union[_common_pb2.OffPeakChargingTimes, _Mapping]] = ..., off_peak_hours_end_time: _Optional[int] = ...) -> None: ...

class HvacClimateKeeperAction(_message.Message):
    __slots__ = ("ClimateKeeperAction", "manual_override", "manual_override_mode")
    class ClimateKeeperAction_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ClimateKeeperAction_Off: _ClassVar[HvacClimateKeeperAction.ClimateKeeperAction_E]
        ClimateKeeperAction_On: _ClassVar[HvacClimateKeeperAction.ClimateKeeperAction_E]
        ClimateKeeperAction_Dog: _ClassVar[HvacClimateKeeperAction.ClimateKeeperAction_E]
        ClimateKeeperAction_Camp: _ClassVar[HvacClimateKeeperAction.ClimateKeeperAction_E]
    ClimateKeeperAction_Off: HvacClimateKeeperAction.ClimateKeeperAction_E
    ClimateKeeperAction_On: HvacClimateKeeperAction.ClimateKeeperAction_E
    ClimateKeeperAction_Dog: HvacClimateKeeperAction.ClimateKeeperAction_E
    ClimateKeeperAction_Camp: HvacClimateKeeperAction.ClimateKeeperAction_E
    class ManualOverrideMode_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        Soc: _ClassVar[HvacClimateKeeperAction.ManualOverrideMode_E]
        Cpd: _ClassVar[HvacClimateKeeperAction.ManualOverrideMode_E]
    Soc: HvacClimateKeeperAction.ManualOverrideMode_E
    Cpd: HvacClimateKeeperAction.ManualOverrideMode_E
    CLIMATEKEEPERACTION_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    MANUAL_OVERRIDE_MODE_FIELD_NUMBER: _ClassVar[int]
    ClimateKeeperAction: HvacClimateKeeperAction.ClimateKeeperAction_E
    manual_override: bool
    manual_override_mode: _containers.RepeatedScalarFieldContainer[HvacClimateKeeperAction.ManualOverrideMode_E]
    def __init__(self, ClimateKeeperAction: _Optional[_Union[HvacClimateKeeperAction.ClimateKeeperAction_E, str]] = ..., manual_override: _Optional[bool] = ..., manual_override_mode: _Optional[_Iterable[_Union[HvacClimateKeeperAction.ManualOverrideMode_E, str]]] = ...) -> None: ...

class HvacRecirculationAction(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: _Optional[bool] = ...) -> None: ...

class SetChargingAmpsAction(_message.Message):
    __slots__ = ("charging_amps",)
    CHARGING_AMPS_FIELD_NUMBER: _ClassVar[int]
    charging_amps: int
    def __init__(self, charging_amps: _Optional[int] = ...) -> None: ...

class RemoveChargeScheduleAction(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class BatchRemoveChargeSchedulesAction(_message.Message):
    __slots__ = ("home", "work", "other")
    HOME_FIELD_NUMBER: _ClassVar[int]
    WORK_FIELD_NUMBER: _ClassVar[int]
    OTHER_FIELD_NUMBER: _ClassVar[int]
    home: bool
    work: bool
    other: bool
    def __init__(self, home: _Optional[bool] = ..., work: _Optional[bool] = ..., other: _Optional[bool] = ...) -> None: ...

class BatchRemovePreconditionSchedulesAction(_message.Message):
    __slots__ = ("home", "work", "other")
    HOME_FIELD_NUMBER: _ClassVar[int]
    WORK_FIELD_NUMBER: _ClassVar[int]
    OTHER_FIELD_NUMBER: _ClassVar[int]
    home: bool
    work: bool
    other: bool
    def __init__(self, home: _Optional[bool] = ..., work: _Optional[bool] = ..., other: _Optional[bool] = ...) -> None: ...

class RemovePreconditionScheduleAction(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class SetCabinOverheatProtectionAction(_message.Message):
    __slots__ = ("on", "fan_only")
    ON_FIELD_NUMBER: _ClassVar[int]
    FAN_ONLY_FIELD_NUMBER: _ClassVar[int]
    on: bool
    fan_only: bool
    def __init__(self, on: _Optional[bool] = ..., fan_only: _Optional[bool] = ...) -> None: ...

class SetVehicleNameAction(_message.Message):
    __slots__ = ("vehicleName",)
    VEHICLENAME_FIELD_NUMBER: _ClassVar[int]
    vehicleName: str
    def __init__(self, vehicleName: _Optional[str] = ...) -> None: ...

class ChargePortDoorClose(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChargePortDoorOpen(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BoomboxAction(_message.Message):
    __slots__ = ("sound",)
    SOUND_FIELD_NUMBER: _ClassVar[int]
    sound: int
    def __init__(self, sound: _Optional[int] = ...) -> None: ...

class SetCopTempAction(_message.Message):
    __slots__ = ("copActivationTemp",)
    COPACTIVATIONTEMP_FIELD_NUMBER: _ClassVar[int]
    copActivationTemp: _vehicle_pb2.ClimateState.CopActivationTemp
    def __init__(self, copActivationTemp: _Optional[_Union[_vehicle_pb2.ClimateState.CopActivationTemp, str]] = ...) -> None: ...

class VehicleControlSetPinToDriveAction(_message.Message):
    __slots__ = ("on", "password")
    ON_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    on: bool
    password: str
    def __init__(self, on: _Optional[bool] = ..., password: _Optional[str] = ...) -> None: ...

class VehicleControlResetPinToDriveAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RemoteStartDrive(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CreateStreamSession(_message.Message):
    __slots__ = ("session_id",)
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    def __init__(self, session_id: _Optional[str] = ...) -> None: ...

class StreamMessage(_message.Message):
    __slots__ = ("session_id", "data")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    data: bytes
    def __init__(self, session_id: _Optional[str] = ..., data: _Optional[bytes] = ...) -> None: ...

class NavigationRequest(_message.Message):
    __slots__ = ("destination", "order")
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    destination: str
    order: RemoteNavTripOrder_E
    def __init__(self, destination: _Optional[str] = ..., order: _Optional[_Union[RemoteNavTripOrder_E, str]] = ...) -> None: ...

class NavigationSuperchargerRequest(_message.Message):
    __slots__ = ("id", "remote_nav_trip_order")
    ID_FIELD_NUMBER: _ClassVar[int]
    REMOTE_NAV_TRIP_ORDER_FIELD_NUMBER: _ClassVar[int]
    id: int
    remote_nav_trip_order: RemoteNavTripOrder_E
    def __init__(self, id: _Optional[int] = ..., remote_nav_trip_order: _Optional[_Union[RemoteNavTripOrder_E, str]] = ...) -> None: ...

class UiSetUpcomingCalendarEntries(_message.Message):
    __slots__ = ("calendar_data",)
    CALENDAR_DATA_FIELD_NUMBER: _ClassVar[int]
    calendar_data: str
    def __init__(self, calendar_data: _Optional[str] = ...) -> None: ...

class VehicleDataSubscription(_message.Message):
    __slots__ = ("pii_key_request", "subscription_duration_s", "subscription_ping_s", "gui_settings_max_update_rate_ms", "charge_state_max_update_rate_ms", "climate_state_max_update_rate_ms", "drive_state_max_update_rate_ms", "vehicle_state_max_update_rate_ms", "vehicle_config_max_update_rate_ms", "location_state_max_update_rate_ms", "closures_state_max_update_rate_ms", "parked_accessory_state_max_update_rate_ms", "charge_schedule_state_max_update_rate_ms", "preconditioning_schedule_state_max_update_rate_ms", "alert_state_max_update_rate_ms", "suspension_state_max_update_rate_ms", "child_presence_detection_state_max_update_rate_ms", "media_now_playing_state_max_update_rate_ms", "media_playback_progress_max_update_rate_ms", "media_volume_state_max_update_rate_ms", "media_authorization_state_max_update_rate_ms", "display_state_max_update_rate_ms", "media_login_state_max_update_rate_ms", "keep_on_accessory_ports_state_max_update_rate_ms", "arcade_state_max_update_rate_ms", "mobile_app_notify_state_max_update_rate_ms")
    class PiiKeyRequest(_message.Message):
        __slots__ = ("subscriber_public_key",)
        SUBSCRIBER_PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
        subscriber_public_key: str
        def __init__(self, subscriber_public_key: _Optional[str] = ...) -> None: ...
    PII_KEY_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTION_DURATION_S_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTION_PING_S_FIELD_NUMBER: _ClassVar[int]
    GUI_SETTINGS_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    CHARGE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    CLIMATE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    DRIVE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_CONFIG_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    LOCATION_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    CLOSURES_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    PARKED_ACCESSORY_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    CHARGE_SCHEDULE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    PRECONDITIONING_SCHEDULE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    ALERT_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    SUSPENSION_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    CHILD_PRESENCE_DETECTION_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_NOW_PLAYING_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_PLAYBACK_PROGRESS_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_VOLUME_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_AUTHORIZATION_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MEDIA_LOGIN_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    KEEP_ON_ACCESSORY_PORTS_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    ARCADE_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    MOBILE_APP_NOTIFY_STATE_MAX_UPDATE_RATE_MS_FIELD_NUMBER: _ClassVar[int]
    pii_key_request: VehicleDataSubscription.PiiKeyRequest
    subscription_duration_s: int
    subscription_ping_s: int
    gui_settings_max_update_rate_ms: int
    charge_state_max_update_rate_ms: int
    climate_state_max_update_rate_ms: int
    drive_state_max_update_rate_ms: int
    vehicle_state_max_update_rate_ms: int
    vehicle_config_max_update_rate_ms: int
    location_state_max_update_rate_ms: int
    closures_state_max_update_rate_ms: int
    parked_accessory_state_max_update_rate_ms: int
    charge_schedule_state_max_update_rate_ms: int
    preconditioning_schedule_state_max_update_rate_ms: int
    alert_state_max_update_rate_ms: int
    suspension_state_max_update_rate_ms: int
    child_presence_detection_state_max_update_rate_ms: int
    media_now_playing_state_max_update_rate_ms: int
    media_playback_progress_max_update_rate_ms: int
    media_volume_state_max_update_rate_ms: int
    media_authorization_state_max_update_rate_ms: int
    display_state_max_update_rate_ms: int
    media_login_state_max_update_rate_ms: int
    keep_on_accessory_ports_state_max_update_rate_ms: int
    arcade_state_max_update_rate_ms: int
    mobile_app_notify_state_max_update_rate_ms: int
    def __init__(self, pii_key_request: _Optional[_Union[VehicleDataSubscription.PiiKeyRequest, _Mapping]] = ..., subscription_duration_s: _Optional[int] = ..., subscription_ping_s: _Optional[int] = ..., gui_settings_max_update_rate_ms: _Optional[int] = ..., charge_state_max_update_rate_ms: _Optional[int] = ..., climate_state_max_update_rate_ms: _Optional[int] = ..., drive_state_max_update_rate_ms: _Optional[int] = ..., vehicle_state_max_update_rate_ms: _Optional[int] = ..., vehicle_config_max_update_rate_ms: _Optional[int] = ..., location_state_max_update_rate_ms: _Optional[int] = ..., closures_state_max_update_rate_ms: _Optional[int] = ..., parked_accessory_state_max_update_rate_ms: _Optional[int] = ..., charge_schedule_state_max_update_rate_ms: _Optional[int] = ..., preconditioning_schedule_state_max_update_rate_ms: _Optional[int] = ..., alert_state_max_update_rate_ms: _Optional[int] = ..., suspension_state_max_update_rate_ms: _Optional[int] = ..., child_presence_detection_state_max_update_rate_ms: _Optional[int] = ..., media_now_playing_state_max_update_rate_ms: _Optional[int] = ..., media_playback_progress_max_update_rate_ms: _Optional[int] = ..., media_volume_state_max_update_rate_ms: _Optional[int] = ..., media_authorization_state_max_update_rate_ms: _Optional[int] = ..., display_state_max_update_rate_ms: _Optional[int] = ..., media_login_state_max_update_rate_ms: _Optional[int] = ..., keep_on_accessory_ports_state_max_update_rate_ms: _Optional[int] = ..., arcade_state_max_update_rate_ms: _Optional[int] = ..., mobile_app_notify_state_max_update_rate_ms: _Optional[int] = ...) -> None: ...

class VehicleDataAck(_message.Message):
    __slots__ = ("charge_state_timestamp", "climate_state_timestamp", "closures_state_timestamp", "drive_state_timestamp", "gui_settings_timestamp", "location_state_timestamp", "vehicle_config_timestamp", "vehicle_state_timestamp", "parked_accessory_state_timestamp", "charge_schedule_state_timestamp", "preconditioning_schedule_state_timestamp", "alert_state_timestamp", "suspension_state_timestamp", "media_now_playing_state_timestamp", "media_playback_progress_timestamp", "media_volume_state_timestamp", "media_authorization_state_timestamp", "display_state_timestamp", "media_login_state_timestamp", "arcade_state_timestamp", "mobile_app_notify_state_timestamp", "decryption_error_field")
    CHARGE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CLIMATE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CLOSURES_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DRIVE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    GUI_SETTINGS_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    LOCATION_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_CONFIG_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    VEHICLE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PARKED_ACCESSORY_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CHARGE_SCHEDULE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    PRECONDITIONING_SCHEDULE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ALERT_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    SUSPENSION_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MEDIA_NOW_PLAYING_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MEDIA_PLAYBACK_PROGRESS_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MEDIA_VOLUME_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MEDIA_AUTHORIZATION_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MEDIA_LOGIN_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ARCADE_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    MOBILE_APP_NOTIFY_STATE_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DECRYPTION_ERROR_FIELD_FIELD_NUMBER: _ClassVar[int]
    charge_state_timestamp: _timestamp_pb2.Timestamp
    climate_state_timestamp: _timestamp_pb2.Timestamp
    closures_state_timestamp: _timestamp_pb2.Timestamp
    drive_state_timestamp: _timestamp_pb2.Timestamp
    gui_settings_timestamp: _timestamp_pb2.Timestamp
    location_state_timestamp: _timestamp_pb2.Timestamp
    vehicle_config_timestamp: _timestamp_pb2.Timestamp
    vehicle_state_timestamp: _timestamp_pb2.Timestamp
    parked_accessory_state_timestamp: _timestamp_pb2.Timestamp
    charge_schedule_state_timestamp: _timestamp_pb2.Timestamp
    preconditioning_schedule_state_timestamp: _timestamp_pb2.Timestamp
    alert_state_timestamp: _timestamp_pb2.Timestamp
    suspension_state_timestamp: _timestamp_pb2.Timestamp
    media_now_playing_state_timestamp: _timestamp_pb2.Timestamp
    media_playback_progress_timestamp: _timestamp_pb2.Timestamp
    media_volume_state_timestamp: _timestamp_pb2.Timestamp
    media_authorization_state_timestamp: _timestamp_pb2.Timestamp
    display_state_timestamp: _timestamp_pb2.Timestamp
    media_login_state_timestamp: _timestamp_pb2.Timestamp
    arcade_state_timestamp: _timestamp_pb2.Timestamp
    mobile_app_notify_state_timestamp: _timestamp_pb2.Timestamp
    decryption_error_field: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, charge_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., climate_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., closures_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., drive_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., gui_settings_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., location_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vehicle_config_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., vehicle_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., parked_accessory_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., charge_schedule_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., preconditioning_schedule_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., alert_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., suspension_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., media_now_playing_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., media_playback_progress_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., media_volume_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., media_authorization_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., display_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., media_login_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., arcade_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., mobile_app_notify_state_timestamp: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., decryption_error_field: _Optional[_Iterable[int]] = ...) -> None: ...

class VitalsSubscription(_message.Message):
    __slots__ = ("session_id",)
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    def __init__(self, session_id: _Optional[int] = ...) -> None: ...

class VitalsAck(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DashcamSaveClipAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PiiKeyRequest(_message.Message):
    __slots__ = ("subscriber_public_key", "pii_key_expiration")
    SUBSCRIBER_PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
    PII_KEY_EXPIRATION_FIELD_NUMBER: _ClassVar[int]
    subscriber_public_key: str
    pii_key_expiration: _timestamp_pb2.Timestamp
    def __init__(self, subscriber_public_key: _Optional[str] = ..., pii_key_expiration: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PseudonymSyncRequest(_message.Message):
    __slots__ = ("last_known_pseudonym_hashed",)
    LAST_KNOWN_PSEUDONYM_HASHED_FIELD_NUMBER: _ClassVar[int]
    last_known_pseudonym_hashed: bytes
    def __init__(self, last_known_pseudonym_hashed: _Optional[bytes] = ...) -> None: ...

class NavigationGpsRequest(_message.Message):
    __slots__ = ("lat", "lon", "order")
    LAT_FIELD_NUMBER: _ClassVar[int]
    LON_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    lat: float
    lon: float
    order: RemoteNavTripOrder_E
    def __init__(self, lat: _Optional[float] = ..., lon: _Optional[float] = ..., order: _Optional[_Union[RemoteNavTripOrder_E, str]] = ...) -> None: ...

class SetRateTariffRequest(_message.Message):
    __slots__ = ("code", "name", "utility", "currency", "daily_charges", "monthly_charges", "monthly_minimum_bill", "demand_charges", "daily_demand_charges", "energy_charges", "max_applicable_demand", "min_applicable_demand", "seasons", "tariff")
    class TOUPeriod(_message.Message):
        __slots__ = ("from_day_of_week", "to_day_of_week", "from_hour", "from_minute", "to_hour", "to_minute")
        FROM_DAY_OF_WEEK_FIELD_NUMBER: _ClassVar[int]
        TO_DAY_OF_WEEK_FIELD_NUMBER: _ClassVar[int]
        FROM_HOUR_FIELD_NUMBER: _ClassVar[int]
        FROM_MINUTE_FIELD_NUMBER: _ClassVar[int]
        TO_HOUR_FIELD_NUMBER: _ClassVar[int]
        TO_MINUTE_FIELD_NUMBER: _ClassVar[int]
        from_day_of_week: int
        to_day_of_week: int
        from_hour: int
        from_minute: int
        to_hour: int
        to_minute: int
        def __init__(self, from_day_of_week: _Optional[int] = ..., to_day_of_week: _Optional[int] = ..., from_hour: _Optional[int] = ..., from_minute: _Optional[int] = ..., to_hour: _Optional[int] = ..., to_minute: _Optional[int] = ...) -> None: ...
    class TOUPeriods(_message.Message):
        __slots__ = ("ON_PEAK", "PARTIAL_PEAK", "OFF_PEAK", "SUPER_OFF_PEAK")
        ON_PEAK_FIELD_NUMBER: _ClassVar[int]
        PARTIAL_PEAK_FIELD_NUMBER: _ClassVar[int]
        OFF_PEAK_FIELD_NUMBER: _ClassVar[int]
        SUPER_OFF_PEAK_FIELD_NUMBER: _ClassVar[int]
        ON_PEAK: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.TOUPeriod]
        PARTIAL_PEAK: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.TOUPeriod]
        OFF_PEAK: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.TOUPeriod]
        SUPER_OFF_PEAK: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.TOUPeriod]
        def __init__(self, ON_PEAK: _Optional[_Iterable[_Union[SetRateTariffRequest.TOUPeriod, _Mapping]]] = ..., PARTIAL_PEAK: _Optional[_Iterable[_Union[SetRateTariffRequest.TOUPeriod, _Mapping]]] = ..., OFF_PEAK: _Optional[_Iterable[_Union[SetRateTariffRequest.TOUPeriod, _Mapping]]] = ..., SUPER_OFF_PEAK: _Optional[_Iterable[_Union[SetRateTariffRequest.TOUPeriod, _Mapping]]] = ...) -> None: ...
    class Season(_message.Message):
        __slots__ = ("from_day", "to_day", "from_month", "to_month", "tou_periods")
        FROM_DAY_FIELD_NUMBER: _ClassVar[int]
        TO_DAY_FIELD_NUMBER: _ClassVar[int]
        FROM_MONTH_FIELD_NUMBER: _ClassVar[int]
        TO_MONTH_FIELD_NUMBER: _ClassVar[int]
        TOU_PERIODS_FIELD_NUMBER: _ClassVar[int]
        from_day: int
        to_day: int
        from_month: int
        to_month: int
        tou_periods: SetRateTariffRequest.TOUPeriods
        def __init__(self, from_day: _Optional[int] = ..., to_day: _Optional[int] = ..., from_month: _Optional[int] = ..., to_month: _Optional[int] = ..., tou_periods: _Optional[_Union[SetRateTariffRequest.TOUPeriods, _Mapping]] = ...) -> None: ...
    class Seasons(_message.Message):
        __slots__ = ("Summer", "Winter", "Season3", "Season4", "Season5")
        SUMMER_FIELD_NUMBER: _ClassVar[int]
        WINTER_FIELD_NUMBER: _ClassVar[int]
        SEASON3_FIELD_NUMBER: _ClassVar[int]
        SEASON4_FIELD_NUMBER: _ClassVar[int]
        SEASON5_FIELD_NUMBER: _ClassVar[int]
        Summer: SetRateTariffRequest.Season
        Winter: SetRateTariffRequest.Season
        Season3: SetRateTariffRequest.Season
        Season4: SetRateTariffRequest.Season
        Season5: SetRateTariffRequest.Season
        def __init__(self, Summer: _Optional[_Union[SetRateTariffRequest.Season, _Mapping]] = ..., Winter: _Optional[_Union[SetRateTariffRequest.Season, _Mapping]] = ..., Season3: _Optional[_Union[SetRateTariffRequest.Season, _Mapping]] = ..., Season4: _Optional[_Union[SetRateTariffRequest.Season, _Mapping]] = ..., Season5: _Optional[_Union[SetRateTariffRequest.Season, _Mapping]] = ...) -> None: ...
    class FixedCharge(_message.Message):
        __slots__ = ("ALL",)
        ALL_FIELD_NUMBER: _ClassVar[int]
        ALL: float
        def __init__(self, ALL: _Optional[float] = ...) -> None: ...
    class RateBand(_message.Message):
        __slots__ = ("ALL", "ON_PEAK", "PARTIAL_PEAK", "OFF_PEAK", "SUPER_OFF_PEAK")
        ALL_FIELD_NUMBER: _ClassVar[int]
        ON_PEAK_FIELD_NUMBER: _ClassVar[int]
        PARTIAL_PEAK_FIELD_NUMBER: _ClassVar[int]
        OFF_PEAK_FIELD_NUMBER: _ClassVar[int]
        SUPER_OFF_PEAK_FIELD_NUMBER: _ClassVar[int]
        ALL: float
        ON_PEAK: float
        PARTIAL_PEAK: float
        OFF_PEAK: float
        SUPER_OFF_PEAK: float
        def __init__(self, ALL: _Optional[float] = ..., ON_PEAK: _Optional[float] = ..., PARTIAL_PEAK: _Optional[float] = ..., OFF_PEAK: _Optional[float] = ..., SUPER_OFF_PEAK: _Optional[float] = ...) -> None: ...
    class DailyCharge(_message.Message):
        __slots__ = ("amount", "name")
        AMOUNT_FIELD_NUMBER: _ClassVar[int]
        NAME_FIELD_NUMBER: _ClassVar[int]
        amount: float
        name: str
        def __init__(self, amount: _Optional[float] = ..., name: _Optional[str] = ...) -> None: ...
    class Charges(_message.Message):
        __slots__ = ("ALL", "Summer", "Winter", "Season3", "Season4", "Season5")
        ALL_FIELD_NUMBER: _ClassVar[int]
        SUMMER_FIELD_NUMBER: _ClassVar[int]
        WINTER_FIELD_NUMBER: _ClassVar[int]
        SEASON3_FIELD_NUMBER: _ClassVar[int]
        SEASON4_FIELD_NUMBER: _ClassVar[int]
        SEASON5_FIELD_NUMBER: _ClassVar[int]
        ALL: SetRateTariffRequest.FixedCharge
        Summer: SetRateTariffRequest.RateBand
        Winter: SetRateTariffRequest.RateBand
        Season3: SetRateTariffRequest.RateBand
        Season4: SetRateTariffRequest.RateBand
        Season5: SetRateTariffRequest.RateBand
        def __init__(self, ALL: _Optional[_Union[SetRateTariffRequest.FixedCharge, _Mapping]] = ..., Summer: _Optional[_Union[SetRateTariffRequest.RateBand, _Mapping]] = ..., Winter: _Optional[_Union[SetRateTariffRequest.RateBand, _Mapping]] = ..., Season3: _Optional[_Union[SetRateTariffRequest.RateBand, _Mapping]] = ..., Season4: _Optional[_Union[SetRateTariffRequest.RateBand, _Mapping]] = ..., Season5: _Optional[_Union[SetRateTariffRequest.RateBand, _Mapping]] = ...) -> None: ...
    class Tariff(_message.Message):
        __slots__ = ("code", "name", "utility", "currency", "daily_charges", "monthly_charges", "monthly_minimum_bill", "demand_charges", "daily_demand_charges", "energy_charges", "max_applicable_demand", "min_applicable_demand", "seasons")
        CODE_FIELD_NUMBER: _ClassVar[int]
        NAME_FIELD_NUMBER: _ClassVar[int]
        UTILITY_FIELD_NUMBER: _ClassVar[int]
        CURRENCY_FIELD_NUMBER: _ClassVar[int]
        DAILY_CHARGES_FIELD_NUMBER: _ClassVar[int]
        MONTHLY_CHARGES_FIELD_NUMBER: _ClassVar[int]
        MONTHLY_MINIMUM_BILL_FIELD_NUMBER: _ClassVar[int]
        DEMAND_CHARGES_FIELD_NUMBER: _ClassVar[int]
        DAILY_DEMAND_CHARGES_FIELD_NUMBER: _ClassVar[int]
        ENERGY_CHARGES_FIELD_NUMBER: _ClassVar[int]
        MAX_APPLICABLE_DEMAND_FIELD_NUMBER: _ClassVar[int]
        MIN_APPLICABLE_DEMAND_FIELD_NUMBER: _ClassVar[int]
        SEASONS_FIELD_NUMBER: _ClassVar[int]
        code: str
        name: str
        utility: str
        currency: str
        daily_charges: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.DailyCharge]
        monthly_charges: float
        monthly_minimum_bill: float
        demand_charges: SetRateTariffRequest.Charges
        daily_demand_charges: SetRateTariffRequest.Charges
        energy_charges: SetRateTariffRequest.Charges
        max_applicable_demand: float
        min_applicable_demand: float
        seasons: SetRateTariffRequest.Seasons
        def __init__(self, code: _Optional[str] = ..., name: _Optional[str] = ..., utility: _Optional[str] = ..., currency: _Optional[str] = ..., daily_charges: _Optional[_Iterable[_Union[SetRateTariffRequest.DailyCharge, _Mapping]]] = ..., monthly_charges: _Optional[float] = ..., monthly_minimum_bill: _Optional[float] = ..., demand_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., daily_demand_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., energy_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., max_applicable_demand: _Optional[float] = ..., min_applicable_demand: _Optional[float] = ..., seasons: _Optional[_Union[SetRateTariffRequest.Seasons, _Mapping]] = ...) -> None: ...
    CODE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    UTILITY_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    DAILY_CHARGES_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_CHARGES_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_MINIMUM_BILL_FIELD_NUMBER: _ClassVar[int]
    DEMAND_CHARGES_FIELD_NUMBER: _ClassVar[int]
    DAILY_DEMAND_CHARGES_FIELD_NUMBER: _ClassVar[int]
    ENERGY_CHARGES_FIELD_NUMBER: _ClassVar[int]
    MAX_APPLICABLE_DEMAND_FIELD_NUMBER: _ClassVar[int]
    MIN_APPLICABLE_DEMAND_FIELD_NUMBER: _ClassVar[int]
    SEASONS_FIELD_NUMBER: _ClassVar[int]
    TARIFF_FIELD_NUMBER: _ClassVar[int]
    code: str
    name: str
    utility: str
    currency: str
    daily_charges: _containers.RepeatedCompositeFieldContainer[SetRateTariffRequest.DailyCharge]
    monthly_charges: float
    monthly_minimum_bill: float
    demand_charges: SetRateTariffRequest.Charges
    daily_demand_charges: SetRateTariffRequest.Charges
    energy_charges: SetRateTariffRequest.Charges
    max_applicable_demand: float
    min_applicable_demand: float
    seasons: SetRateTariffRequest.Seasons
    tariff: SetRateTariffRequest.Tariff
    def __init__(self, code: _Optional[str] = ..., name: _Optional[str] = ..., utility: _Optional[str] = ..., currency: _Optional[str] = ..., daily_charges: _Optional[_Iterable[_Union[SetRateTariffRequest.DailyCharge, _Mapping]]] = ..., monthly_charges: _Optional[float] = ..., monthly_minimum_bill: _Optional[float] = ..., demand_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., daily_demand_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., energy_charges: _Optional[_Union[SetRateTariffRequest.Charges, _Mapping]] = ..., max_applicable_demand: _Optional[float] = ..., min_applicable_demand: _Optional[float] = ..., seasons: _Optional[_Union[SetRateTariffRequest.Seasons, _Mapping]] = ..., tariff: _Optional[_Union[SetRateTariffRequest.Tariff, _Mapping]] = ...) -> None: ...

class GetRateTariffRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VideoRequestAction(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class TakeDrivenoteAction(_message.Message):
    __slots__ = ("note",)
    NOTE_FIELD_NUMBER: _ClassVar[int]
    note: str
    def __init__(self, note: _Optional[str] = ...) -> None: ...

class BluetoothClassicPairingRequest(_message.Message):
    __slots__ = ("utf8_name", "mac_address")
    UTF8_NAME_FIELD_NUMBER: _ClassVar[int]
    MAC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    utf8_name: str
    mac_address: bytes
    def __init__(self, utf8_name: _Optional[str] = ..., mac_address: _Optional[bytes] = ...) -> None: ...

class AddManagedChargingSiteRequest(_message.Message):
    __slots__ = ("site",)
    SITE_FIELD_NUMBER: _ClassVar[int]
    site: ManagedChargingSite
    def __init__(self, site: _Optional[_Union[ManagedChargingSite, _Mapping]] = ...) -> None: ...

class ManagedChargingSite(_message.Message):
    __slots__ = ("public_key", "manager_type", "lat_lon")
    PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
    MANAGER_TYPE_FIELD_NUMBER: _ClassVar[int]
    LAT_LON_FIELD_NUMBER: _ClassVar[int]
    public_key: str
    manager_type: ManagerType
    lat_lon: _common_pb2.LatLong
    def __init__(self, public_key: _Optional[str] = ..., manager_type: _Optional[_Union[ManagerType, _Mapping]] = ..., lat_lon: _Optional[_Union[_common_pb2.LatLong, _Mapping]] = ...) -> None: ...

class ManagerType(_message.Message):
    __slots__ = ("site_controller",)
    SITE_CONTROLLER_FIELD_NUMBER: _ClassVar[int]
    site_controller: SiteController
    def __init__(self, site_controller: _Optional[_Union[SiteController, _Mapping]] = ...) -> None: ...

class SiteController(_message.Message):
    __slots__ = ("din",)
    DIN_FIELD_NUMBER: _ClassVar[int]
    din: str
    def __init__(self, din: _Optional[str] = ...) -> None: ...

class RemoveManagedChargingSiteRequest(_message.Message):
    __slots__ = ("public_key",)
    PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
    public_key: str
    def __init__(self, public_key: _Optional[str] = ...) -> None: ...

class NavigationRouteAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AutoStwHeatAction(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: _Optional[bool] = ...) -> None: ...

class StwHeatLevelAction(_message.Message):
    __slots__ = ("stw_heat_level",)
    STW_HEAT_LEVEL_FIELD_NUMBER: _ClassVar[int]
    stw_heat_level: _common_pb2.StwHeatLevel
    def __init__(self, stw_heat_level: _Optional[_Union[_common_pb2.StwHeatLevel, str]] = ...) -> None: ...

class GetManagedChargingSitesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateChargeOnSolarFeatureRequest(_message.Message):
    __slots__ = ("charge_on_solar",)
    CHARGE_ON_SOLAR_FIELD_NUMBER: _ClassVar[int]
    charge_on_solar: ChargeOnSolarFeature
    def __init__(self, charge_on_solar: _Optional[_Union[ChargeOnSolarFeature, _Mapping]] = ...) -> None: ...

class GetChargeOnSolarFeatureRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetChargeOnSolarFeatureResponse(_message.Message):
    __slots__ = ("charge_on_solar",)
    CHARGE_ON_SOLAR_FIELD_NUMBER: _ClassVar[int]
    charge_on_solar: ChargeOnSolarFeature
    def __init__(self, charge_on_solar: _Optional[_Union[ChargeOnSolarFeature, _Mapping]] = ...) -> None: ...

class ChargeOnSolarFeature(_message.Message):
    __slots__ = ("enabled", "lower_charge_limit", "upper_charge_limit")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    LOWER_CHARGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    UPPER_CHARGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    lower_charge_limit: float
    upper_charge_limit: float
    def __init__(self, enabled: _Optional[bool] = ..., lower_charge_limit: _Optional[float] = ..., upper_charge_limit: _Optional[float] = ...) -> None: ...

class DrivingClearSpeedLimitPinAdminAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetOutletsOnOffAction(_message.Message):
    __slots__ = ("outlet_request",)
    class OutletRequest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OUTLET_REQUEST_OFF: _ClassVar[SetOutletsOnOffAction.OutletRequest]
        OUTLET_REQUEST_CABIN_AND_BED: _ClassVar[SetOutletsOnOffAction.OutletRequest]
        OUTLET_REQUEST_CABIN: _ClassVar[SetOutletsOnOffAction.OutletRequest]
    OUTLET_REQUEST_OFF: SetOutletsOnOffAction.OutletRequest
    OUTLET_REQUEST_CABIN_AND_BED: SetOutletsOnOffAction.OutletRequest
    OUTLET_REQUEST_CABIN: SetOutletsOnOffAction.OutletRequest
    OUTLET_REQUEST_FIELD_NUMBER: _ClassVar[int]
    outlet_request: SetOutletsOnOffAction.OutletRequest
    def __init__(self, outlet_request: _Optional[_Union[SetOutletsOnOffAction.OutletRequest, str]] = ...) -> None: ...

class SetOutletTimerAction(_message.Message):
    __slots__ = ("num_minutes",)
    NUM_MINUTES_FIELD_NUMBER: _ClassVar[int]
    num_minutes: int
    def __init__(self, num_minutes: _Optional[int] = ...) -> None: ...

class SetOutletSocLimitAction(_message.Message):
    __slots__ = ("percent",)
    PERCENT_FIELD_NUMBER: _ClassVar[int]
    percent: int
    def __init__(self, percent: _Optional[int] = ...) -> None: ...

class SetPowerFeedOnOffAction(_message.Message):
    __slots__ = ("power_feed_request",)
    class PowerFeedRequest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        POWER_FEED_REQUEST_OFF: _ClassVar[SetPowerFeedOnOffAction.PowerFeedRequest]
        POWER_FEED_REQUEST_FEED_1: _ClassVar[SetPowerFeedOnOffAction.PowerFeedRequest]
        POWER_FEED_REQUEST_FEED_2: _ClassVar[SetPowerFeedOnOffAction.PowerFeedRequest]
        POWER_FEED_REQUEST_FEED_1_AND_FEED_2: _ClassVar[SetPowerFeedOnOffAction.PowerFeedRequest]
    POWER_FEED_REQUEST_OFF: SetPowerFeedOnOffAction.PowerFeedRequest
    POWER_FEED_REQUEST_FEED_1: SetPowerFeedOnOffAction.PowerFeedRequest
    POWER_FEED_REQUEST_FEED_2: SetPowerFeedOnOffAction.PowerFeedRequest
    POWER_FEED_REQUEST_FEED_1_AND_FEED_2: SetPowerFeedOnOffAction.PowerFeedRequest
    POWER_FEED_REQUEST_FIELD_NUMBER: _ClassVar[int]
    power_feed_request: SetPowerFeedOnOffAction.PowerFeedRequest
    def __init__(self, power_feed_request: _Optional[_Union[SetPowerFeedOnOffAction.PowerFeedRequest, str]] = ...) -> None: ...

class SetPowerFeedTimerAction(_message.Message):
    __slots__ = ("num_minutes",)
    NUM_MINUTES_FIELD_NUMBER: _ClassVar[int]
    num_minutes: int
    def __init__(self, num_minutes: _Optional[int] = ...) -> None: ...

class SetPowerFeedSocLimitAction(_message.Message):
    __slots__ = ("percent",)
    PERCENT_FIELD_NUMBER: _ClassVar[int]
    percent: int
    def __init__(self, percent: _Optional[int] = ...) -> None: ...

class SetTrailerLightTestStartStopAction(_message.Message):
    __slots__ = ("start_stop",)
    START_STOP_FIELD_NUMBER: _ClassVar[int]
    start_stop: bool
    def __init__(self, start_stop: _Optional[bool] = ...) -> None: ...

class SetTruckBedLightAutoStateAction(_message.Message):
    __slots__ = ("power_state",)
    POWER_STATE_FIELD_NUMBER: _ClassVar[int]
    power_state: bool
    def __init__(self, power_state: _Optional[bool] = ...) -> None: ...

class SetTruckBedLightBrightnessAction(_message.Message):
    __slots__ = ("brightness",)
    BRIGHTNESS_FIELD_NUMBER: _ClassVar[int]
    brightness: int
    def __init__(self, brightness: _Optional[int] = ...) -> None: ...

class VehicleControlResetPinToDriveAdminAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class NavigationWaypointsRequest(_message.Message):
    __slots__ = ("waypoints", "trip_plan_options")
    class TripPlanOptions(_message.Message):
        __slots__ = ("destination_start_soe", "destination_arrival_soe")
        DESTINATION_START_SOE_FIELD_NUMBER: _ClassVar[int]
        DESTINATION_ARRIVAL_SOE_FIELD_NUMBER: _ClassVar[int]
        destination_start_soe: int
        destination_arrival_soe: int
        def __init__(self, destination_start_soe: _Optional[int] = ..., destination_arrival_soe: _Optional[int] = ...) -> None: ...
    WAYPOINTS_FIELD_NUMBER: _ClassVar[int]
    TRIP_PLAN_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    waypoints: str
    trip_plan_options: NavigationWaypointsRequest.TripPlanOptions
    def __init__(self, waypoints: _Optional[str] = ..., trip_plan_options: _Optional[_Union[NavigationWaypointsRequest.TripPlanOptions, _Mapping]] = ...) -> None: ...

class SetPowershareFeatureAction(_message.Message):
    __slots__ = ("powershare_feature_request",)
    class PowershareFeatureRequest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        POWERSHARE_FEATURE_REQUEST_OFF: _ClassVar[SetPowershareFeatureAction.PowershareFeatureRequest]
        POWERSHARE_FEATURE_REQUEST_ON: _ClassVar[SetPowershareFeatureAction.PowershareFeatureRequest]
    POWERSHARE_FEATURE_REQUEST_OFF: SetPowershareFeatureAction.PowershareFeatureRequest
    POWERSHARE_FEATURE_REQUEST_ON: SetPowershareFeatureAction.PowershareFeatureRequest
    POWERSHARE_FEATURE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    powershare_feature_request: SetPowershareFeatureAction.PowershareFeatureRequest
    def __init__(self, powershare_feature_request: _Optional[_Union[SetPowershareFeatureAction.PowershareFeatureRequest, str]] = ...) -> None: ...

class SetPowershareDischargeLimitAction(_message.Message):
    __slots__ = ("powershare_discharge_limit",)
    POWERSHARE_DISCHARGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    powershare_discharge_limit: int
    def __init__(self, powershare_discharge_limit: _Optional[int] = ...) -> None: ...

class SetPowershareRequestAction(_message.Message):
    __slots__ = ("powershare_request",)
    class PowershareRequest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        POWERSHARE_REQUEST_OFF: _ClassVar[SetPowershareRequestAction.PowershareRequest]
        POWERSHARE_REQUEST_ON: _ClassVar[SetPowershareRequestAction.PowershareRequest]
    POWERSHARE_REQUEST_OFF: SetPowershareRequestAction.PowershareRequest
    POWERSHARE_REQUEST_ON: SetPowershareRequestAction.PowershareRequest
    POWERSHARE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    powershare_request: SetPowershareRequestAction.PowershareRequest
    def __init__(self, powershare_request: _Optional[_Union[SetPowershareRequestAction.PowershareRequest, str]] = ...) -> None: ...

class SetTentModeRequestAction(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: _Optional[bool] = ...) -> None: ...

class SetZoneLightRequestAction(_message.Message):
    __slots__ = ("zone_light_request",)
    class ZoneLightRequest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ZONE_LIGHT_REQUEST_OFF: _ClassVar[SetZoneLightRequestAction.ZoneLightRequest]
        ZONE_LIGHT_REQUEST_LOW: _ClassVar[SetZoneLightRequestAction.ZoneLightRequest]
        ZONE_LIGHT_REQUEST_MED: _ClassVar[SetZoneLightRequestAction.ZoneLightRequest]
        ZONE_LIGHT_REQUEST_HIGH: _ClassVar[SetZoneLightRequestAction.ZoneLightRequest]
    ZONE_LIGHT_REQUEST_OFF: SetZoneLightRequestAction.ZoneLightRequest
    ZONE_LIGHT_REQUEST_LOW: SetZoneLightRequestAction.ZoneLightRequest
    ZONE_LIGHT_REQUEST_MED: SetZoneLightRequestAction.ZoneLightRequest
    ZONE_LIGHT_REQUEST_HIGH: SetZoneLightRequestAction.ZoneLightRequest
    ZONE_LIGHT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    zone_light_request: SetZoneLightRequestAction.ZoneLightRequest
    def __init__(self, zone_light_request: _Optional[_Union[SetZoneLightRequestAction.ZoneLightRequest, str]] = ...) -> None: ...

class SetLightbarBrightnessAction(_message.Message):
    __slots__ = ("brightness_request",)
    BRIGHTNESS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    brightness_request: int
    def __init__(self, brightness_request: _Optional[int] = ...) -> None: ...

class SetLightbarMiddleAction(_message.Message):
    __slots__ = ("middle_light_request",)
    MIDDLE_LIGHT_REQUEST_FIELD_NUMBER: _ClassVar[int]
    middle_light_request: bool
    def __init__(self, middle_light_request: _Optional[bool] = ...) -> None: ...

class SetLightbarDitchAction(_message.Message):
    __slots__ = ("ditch_lights_request",)
    DITCH_LIGHTS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ditch_lights_request: bool
    def __init__(self, ditch_lights_request: _Optional[bool] = ...) -> None: ...

class GetMessagesAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TeslaAuthResponseAction(_message.Message):
    __slots__ = ("client_id", "scope", "access_token", "refresh_token", "expiry_timestamp", "error", "scoped_token")
    CLIENT_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    REFRESH_TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRY_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    SCOPED_TOKEN_FIELD_NUMBER: _ClassVar[int]
    client_id: str
    scope: str
    access_token: str
    refresh_token: str
    expiry_timestamp: int
    error: str
    scoped_token: str
    def __init__(self, client_id: _Optional[str] = ..., scope: _Optional[str] = ..., access_token: _Optional[str] = ..., refresh_token: _Optional[str] = ..., expiry_timestamp: _Optional[int] = ..., error: _Optional[str] = ..., scoped_token: _Optional[str] = ...) -> None: ...

class NavigationGpsDestinationRequest(_message.Message):
    __slots__ = ("lat", "lon", "destination", "order")
    LAT_FIELD_NUMBER: _ClassVar[int]
    LON_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    lat: float
    lon: float
    destination: str
    order: RemoteNavTripOrder_E
    def __init__(self, lat: _Optional[float] = ..., lon: _Optional[float] = ..., destination: _Optional[str] = ..., order: _Optional[_Union[RemoteNavTripOrder_E, str]] = ...) -> None: ...

class ParentalControlsClearPinAction(_message.Message):
    __slots__ = ("pin",)
    PIN_FIELD_NUMBER: _ClassVar[int]
    pin: str
    def __init__(self, pin: _Optional[str] = ...) -> None: ...

class ParentalControlsClearPinAdminAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ParentalControlsAction(_message.Message):
    __slots__ = ("activate", "pin")
    ACTIVATE_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    activate: bool
    pin: str
    def __init__(self, activate: _Optional[bool] = ..., pin: _Optional[str] = ...) -> None: ...

class ParentalControlsEnableSettingsAction(_message.Message):
    __slots__ = ("setting", "enable")
    class ParentalControlsSetting_E(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SpeedLimit: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        Acceleration: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        SafetyFeatures: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        Curfew: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        BrowserBlocked: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        TheaterBlocked: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
        ArcadeBlocked: _ClassVar[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E]
    SpeedLimit: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    Acceleration: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    SafetyFeatures: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    Curfew: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    BrowserBlocked: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    TheaterBlocked: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    ArcadeBlocked: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    SETTING_FIELD_NUMBER: _ClassVar[int]
    ENABLE_FIELD_NUMBER: _ClassVar[int]
    setting: ParentalControlsEnableSettingsAction.ParentalControlsSetting_E
    enable: bool
    def __init__(self, setting: _Optional[_Union[ParentalControlsEnableSettingsAction.ParentalControlsSetting_E, str]] = ..., enable: _Optional[bool] = ...) -> None: ...

class ParentalControlsSetSpeedLimitAction(_message.Message):
    __slots__ = ("limit_mph",)
    LIMIT_MPH_FIELD_NUMBER: _ClassVar[int]
    limit_mph: float
    def __init__(self, limit_mph: _Optional[float] = ...) -> None: ...

class CancelSohTestAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopLightShowAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartLightShowAction(_message.Message):
    __slots__ = ("show_index", "start_time", "volume", "dance_moves")
    SHOW_INDEX_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    DANCE_MOVES_FIELD_NUMBER: _ClassVar[int]
    show_index: int
    start_time: int
    volume: float
    dance_moves: bool
    def __init__(self, show_index: _Optional[int] = ..., start_time: _Optional[int] = ..., volume: _Optional[float] = ..., dance_moves: _Optional[bool] = ...) -> None: ...

class SetSuspensionLevelAction(_message.Message):
    __slots__ = ("suspension_level",)
    class SuspensionLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SUSPENSION_LEVEL_INVALID: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_ENTRY: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_LOW: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_MEDIUM: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_HIGH: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_VERY_HIGH: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
        SUSPENSION_LEVEL_EXTRACT: _ClassVar[SetSuspensionLevelAction.SuspensionLevel]
    SUSPENSION_LEVEL_INVALID: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_ENTRY: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_LOW: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_MEDIUM: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_HIGH: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_VERY_HIGH: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_EXTRACT: SetSuspensionLevelAction.SuspensionLevel
    SUSPENSION_LEVEL_FIELD_NUMBER: _ClassVar[int]
    suspension_level: SetSuspensionLevelAction.SuspensionLevel
    def __init__(self, suspension_level: _Optional[_Union[SetSuspensionLevelAction.SuspensionLevel, str]] = ...) -> None: ...

class SetDischargeLimitAction(_message.Message):
    __slots__ = ("discharge_limit",)
    DISCHARGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    discharge_limit: int
    def __init__(self, discharge_limit: _Optional[int] = ...) -> None: ...

class SetLowPowerModeAction(_message.Message):
    __slots__ = ("low_power_mode",)
    LOW_POWER_MODE_FIELD_NUMBER: _ClassVar[int]
    low_power_mode: bool
    def __init__(self, low_power_mode: _Optional[bool] = ...) -> None: ...

class SetTemperatureUnitAction(_message.Message):
    __slots__ = ("unit",)
    class Unit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNIT_FAHRENHEIT: _ClassVar[SetTemperatureUnitAction.Unit]
        UNIT_CELSIUS: _ClassVar[SetTemperatureUnitAction.Unit]
    UNIT_FAHRENHEIT: SetTemperatureUnitAction.Unit
    UNIT_CELSIUS: SetTemperatureUnitAction.Unit
    UNIT_FIELD_NUMBER: _ClassVar[int]
    unit: SetTemperatureUnitAction.Unit
    def __init__(self, unit: _Optional[_Union[SetTemperatureUnitAction.Unit, str]] = ...) -> None: ...

class SetDistanceUnitAction(_message.Message):
    __slots__ = ("unit",)
    class Unit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNIT_MILES: _ClassVar[SetDistanceUnitAction.Unit]
        UNIT_KILOMETERS: _ClassVar[SetDistanceUnitAction.Unit]
    UNIT_MILES: SetDistanceUnitAction.Unit
    UNIT_KILOMETERS: SetDistanceUnitAction.Unit
    UNIT_FIELD_NUMBER: _ClassVar[int]
    unit: SetDistanceUnitAction.Unit
    def __init__(self, unit: _Optional[_Union[SetDistanceUnitAction.Unit, str]] = ...) -> None: ...

class SetTimeDisplayFormatAction(_message.Message):
    __slots__ = ("format",)
    class Format(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FORMAT_12_HOUR: _ClassVar[SetTimeDisplayFormatAction.Format]
        FORMAT_24_HOUR: _ClassVar[SetTimeDisplayFormatAction.Format]
    FORMAT_12_HOUR: SetTimeDisplayFormatAction.Format
    FORMAT_24_HOUR: SetTimeDisplayFormatAction.Format
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    format: SetTimeDisplayFormatAction.Format
    def __init__(self, format: _Optional[_Union[SetTimeDisplayFormatAction.Format, str]] = ...) -> None: ...

class SetTirePressureUnitAction(_message.Message):
    __slots__ = ("unit",)
    class Unit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNIT_PSI: _ClassVar[SetTirePressureUnitAction.Unit]
        UNIT_BAR: _ClassVar[SetTirePressureUnitAction.Unit]
    UNIT_PSI: SetTirePressureUnitAction.Unit
    UNIT_BAR: SetTirePressureUnitAction.Unit
    UNIT_FIELD_NUMBER: _ClassVar[int]
    unit: SetTirePressureUnitAction.Unit
    def __init__(self, unit: _Optional[_Union[SetTirePressureUnitAction.Unit, str]] = ...) -> None: ...

class SetEnergyDisplayFormatAction(_message.Message):
    __slots__ = ("format",)
    class Format(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FORMAT_PERCENTAGE: _ClassVar[SetEnergyDisplayFormatAction.Format]
        FORMAT_DISTANCE: _ClassVar[SetEnergyDisplayFormatAction.Format]
    FORMAT_PERCENTAGE: SetEnergyDisplayFormatAction.Format
    FORMAT_DISTANCE: SetEnergyDisplayFormatAction.Format
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    format: SetEnergyDisplayFormatAction.Format
    def __init__(self, format: _Optional[_Union[SetEnergyDisplayFormatAction.Format, str]] = ...) -> None: ...

class DisplayStateAction(_message.Message):
    __slots__ = ("displayBrightnessAutoRequest", "displayBrightnessScalePreferenceRequest")
    DISPLAYBRIGHTNESSAUTOREQUEST_FIELD_NUMBER: _ClassVar[int]
    DISPLAYBRIGHTNESSSCALEPREFERENCEREQUEST_FIELD_NUMBER: _ClassVar[int]
    displayBrightnessAutoRequest: bool
    displayBrightnessScalePreferenceRequest: int
    def __init__(self, displayBrightnessAutoRequest: _Optional[bool] = ..., displayBrightnessScalePreferenceRequest: _Optional[int] = ...) -> None: ...

class SetKeepAccessoryPowerModeAction(_message.Message):
    __slots__ = ("keep_accessory_power_mode",)
    KEEP_ACCESSORY_POWER_MODE_FIELD_NUMBER: _ClassVar[int]
    keep_accessory_power_mode: bool
    def __init__(self, keep_accessory_power_mode: _Optional[bool] = ...) -> None: ...

class SetupCloudProfileWithLocalProfileUuidAction(_message.Message):
    __slots__ = ("cloud_vault_uuid", "local_profile_uuid", "delete_local_profile_after_setup")
    CLOUD_VAULT_UUID_FIELD_NUMBER: _ClassVar[int]
    LOCAL_PROFILE_UUID_FIELD_NUMBER: _ClassVar[int]
    DELETE_LOCAL_PROFILE_AFTER_SETUP_FIELD_NUMBER: _ClassVar[int]
    cloud_vault_uuid: str
    local_profile_uuid: str
    delete_local_profile_after_setup: bool
    def __init__(self, cloud_vault_uuid: _Optional[str] = ..., local_profile_uuid: _Optional[str] = ..., delete_local_profile_after_setup: _Optional[bool] = ...) -> None: ...

class GetLocalProfilesForVaultUuidAction(_message.Message):
    __slots__ = ("vault_uuid",)
    VAULT_UUID_FIELD_NUMBER: _ClassVar[int]
    vault_uuid: str
    def __init__(self, vault_uuid: _Optional[str] = ...) -> None: ...

class FetchKeysInfoAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteDashcamClipsAction(_message.Message):
    __slots__ = ("delete_clips",)
    DELETE_CLIPS_FIELD_NUMBER: _ClassVar[int]
    delete_clips: bool
    def __init__(self, delete_clips: _Optional[bool] = ...) -> None: ...

class FormatUSBAction(_message.Message):
    __slots__ = ("format_usb",)
    FORMAT_USB_FIELD_NUMBER: _ClassVar[int]
    format_usb: bool
    def __init__(self, format_usb: _Optional[bool] = ...) -> None: ...

class BandwidthTest(_message.Message):
    __slots__ = ("requested_size",)
    REQUESTED_SIZE_FIELD_NUMBER: _ClassVar[int]
    requested_size: int
    def __init__(self, requested_size: _Optional[int] = ...) -> None: ...

class PhoneUnitPreferences(_message.Message):
    __slots__ = ("distance_unit", "temperature_unit")
    DISTANCE_UNIT_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_UNIT_FIELD_NUMBER: _ClassVar[int]
    distance_unit: SetDistanceUnitAction.Unit
    temperature_unit: SetTemperatureUnitAction.Unit
    def __init__(self, distance_unit: _Optional[_Union[SetDistanceUnitAction.Unit, str]] = ..., temperature_unit: _Optional[_Union[SetTemperatureUnitAction.Unit, str]] = ...) -> None: ...

class SetPhoneSettingPreferencesAction(_message.Message):
    __slots__ = ("font_size", "language", "unit_preferences")
    class FontSize(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FONT_SIZE_STANDARD: _ClassVar[SetPhoneSettingPreferencesAction.FontSize]
        FONT_SIZE_LARGE: _ClassVar[SetPhoneSettingPreferencesAction.FontSize]
    FONT_SIZE_STANDARD: SetPhoneSettingPreferencesAction.FontSize
    FONT_SIZE_LARGE: SetPhoneSettingPreferencesAction.FontSize
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    UNIT_PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    font_size: SetPhoneSettingPreferencesAction.FontSize
    language: str
    unit_preferences: PhoneUnitPreferences
    def __init__(self, font_size: _Optional[_Union[SetPhoneSettingPreferencesAction.FontSize, str]] = ..., language: _Optional[str] = ..., unit_preferences: _Optional[_Union[PhoneUnitPreferences, _Mapping]] = ...) -> None: ...

class CancelVehicleDataSubscription(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetUpkeepUsernameAction(_message.Message):
    __slots__ = ("username",)
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    username: str
    def __init__(self, username: _Optional[str] = ...) -> None: ...

class DrivingSetCruiseSpeedLimitAction(_message.Message):
    __slots__ = ("limitMph",)
    LIMITMPH_FIELD_NUMBER: _ClassVar[int]
    limitMph: float
    def __init__(self, limitMph: _Optional[float] = ...) -> None: ...

class SetDeckLightAction(_message.Message):
    __slots__ = ("on",)
    ON_FIELD_NUMBER: _ClassVar[int]
    on: bool
    def __init__(self, on: _Optional[bool] = ...) -> None: ...

class SetKeepOnCabin12vPortAction(_message.Message):
    __slots__ = ("keepOnMode",)
    KEEPONMODE_FIELD_NUMBER: _ClassVar[int]
    keepOnMode: _vehicle_pb2.KeepOnAccessoryPortRequest
    def __init__(self, keepOnMode: _Optional[_Union[_vehicle_pb2.KeepOnAccessoryPortRequest, str]] = ...) -> None: ...

class SetKeepOnCabin48vPortAction(_message.Message):
    __slots__ = ("keepOnMode",)
    KEEPONMODE_FIELD_NUMBER: _ClassVar[int]
    keepOnMode: _vehicle_pb2.KeepOnAccessoryPortRequest
    def __init__(self, keepOnMode: _Optional[_Union[_vehicle_pb2.KeepOnAccessoryPortRequest, str]] = ...) -> None: ...

class ManualPreconditioningAction(_message.Message):
    __slots__ = ("start", "stop")
    START_FIELD_NUMBER: _ClassVar[int]
    STOP_FIELD_NUMBER: _ClassVar[int]
    start: _common_pb2.Void
    stop: _common_pb2.Void
    def __init__(self, start: _Optional[_Union[_common_pb2.Void, _Mapping]] = ..., stop: _Optional[_Union[_common_pb2.Void, _Mapping]] = ...) -> None: ...

class GamepadInputAction(_message.Message):
    __slots__ = ("field_1", "timestampMsDeprecated")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMPMSDEPRECATED_FIELD_NUMBER: _ClassVar[int]
    field_1: bytes
    timestampMsDeprecated: int
    def __init__(self, field_1: _Optional[bytes] = ..., timestampMsDeprecated: _Optional[int] = ...) -> None: ...

class GamepadConnectAction(_message.Message):
    __slots__ = ("field_1",)
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    field_1: bool
    def __init__(self, field_1: _Optional[bool] = ...) -> None: ...

class GamepadConnectResponse(_message.Message):
    __slots__ = ("status", "playerIndex", "maxPlayers")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PLAYERINDEX_FIELD_NUMBER: _ClassVar[int]
    MAXPLAYERS_FIELD_NUMBER: _ClassVar[int]
    status: GamepadConnectStatus
    playerIndex: int
    maxPlayers: int
    def __init__(self, status: _Optional[_Union[GamepadConnectStatus, str]] = ..., playerIndex: _Optional[int] = ..., maxPlayers: _Optional[int] = ...) -> None: ...

class GamepadHeartbeat(_message.Message):
    __slots__ = ("playerIndex", "activePlayers", "maxPlayers", "lastSequence", "framesReceived", "framesDropped", "activeGame")
    PLAYERINDEX_FIELD_NUMBER: _ClassVar[int]
    ACTIVEPLAYERS_FIELD_NUMBER: _ClassVar[int]
    MAXPLAYERS_FIELD_NUMBER: _ClassVar[int]
    LASTSEQUENCE_FIELD_NUMBER: _ClassVar[int]
    FRAMESRECEIVED_FIELD_NUMBER: _ClassVar[int]
    FRAMESDROPPED_FIELD_NUMBER: _ClassVar[int]
    ACTIVEGAME_FIELD_NUMBER: _ClassVar[int]
    playerIndex: int
    activePlayers: int
    maxPlayers: int
    lastSequence: int
    framesReceived: int
    framesDropped: int
    activeGame: str
    def __init__(self, playerIndex: _Optional[int] = ..., activePlayers: _Optional[int] = ..., maxPlayers: _Optional[int] = ..., lastSequence: _Optional[int] = ..., framesReceived: _Optional[int] = ..., framesDropped: _Optional[int] = ..., activeGame: _Optional[str] = ...) -> None: ...

class GamepadRumble(_message.Message):
    __slots__ = ("strongMagnitude", "weakMagnitude", "durationMs")
    STRONGMAGNITUDE_FIELD_NUMBER: _ClassVar[int]
    WEAKMAGNITUDE_FIELD_NUMBER: _ClassVar[int]
    DURATIONMS_FIELD_NUMBER: _ClassVar[int]
    strongMagnitude: int
    weakMagnitude: int
    durationMs: int
    def __init__(self, strongMagnitude: _Optional[int] = ..., weakMagnitude: _Optional[int] = ..., durationMs: _Optional[int] = ...) -> None: ...

class LaunchAppAction(_message.Message):
    __slots__ = ("appName",)
    APPNAME_FIELD_NUMBER: _ClassVar[int]
    appName: str
    def __init__(self, appName: _Optional[str] = ...) -> None: ...

class GetAppCatalogAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetAppStatusesAction(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AppCatalogEntry(_message.Message):
    __slots__ = ("field_1", "field_2", "kind", "showInLauncher", "field_5", "numPlayers", "controls")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    FIELD_2_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SHOWINLAUNCHER_FIELD_NUMBER: _ClassVar[int]
    FIELD_5_FIELD_NUMBER: _ClassVar[int]
    NUMPLAYERS_FIELD_NUMBER: _ClassVar[int]
    CONTROLS_FIELD_NUMBER: _ClassVar[int]
    field_1: str
    field_2: str
    kind: AppKind
    showInLauncher: bool
    field_5: str
    numPlayers: str
    controls: _containers.RepeatedScalarFieldContainer[AppControl]
    def __init__(self, field_1: _Optional[str] = ..., field_2: _Optional[str] = ..., kind: _Optional[_Union[AppKind, str]] = ..., showInLauncher: _Optional[bool] = ..., field_5: _Optional[str] = ..., numPlayers: _Optional[str] = ..., controls: _Optional[_Iterable[_Union[AppControl, str]]] = ...) -> None: ...

class AppCatalogResponse(_message.Message):
    __slots__ = ("catalogId", "entries")
    CATALOGID_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    catalogId: int
    entries: _containers.RepeatedCompositeFieldContainer[AppCatalogEntry]
    def __init__(self, catalogId: _Optional[int] = ..., entries: _Optional[_Iterable[_Union[AppCatalogEntry, _Mapping]]] = ...) -> None: ...

class AppStatus(_message.Message):
    __slots__ = ("field_1", "installState")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    INSTALLSTATE_FIELD_NUMBER: _ClassVar[int]
    field_1: str
    installState: AppInstallState
    def __init__(self, field_1: _Optional[str] = ..., installState: _Optional[_Union[AppInstallState, str]] = ...) -> None: ...

class AppStatusesResponse(_message.Message):
    __slots__ = ("statusVersion", "statuses")
    STATUSVERSION_FIELD_NUMBER: _ClassVar[int]
    STATUSES_FIELD_NUMBER: _ClassVar[int]
    statusVersion: str
    statuses: _containers.RepeatedCompositeFieldContainer[AppStatus]
    def __init__(self, statusVersion: _Optional[str] = ..., statuses: _Optional[_Iterable[_Union[AppStatus, _Mapping]]] = ...) -> None: ...

class MediaSearchAction(_message.Message):
    __slots__ = ("source", "field_2", "mediaType")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    FIELD_2_FIELD_NUMBER: _ClassVar[int]
    MEDIATYPE_FIELD_NUMBER: _ClassVar[int]
    source: _vehicle_pb2.MediaSourceType
    field_2: str
    mediaType: MediaType
    def __init__(self, source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., field_2: _Optional[str] = ..., mediaType: _Optional[_Union[MediaType, str]] = ...) -> None: ...

class SearchItem(_message.Message):
    __slots__ = ("field_1", "field_2", "field_3", "field_4", "image", "source", "topResult")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    FIELD_2_FIELD_NUMBER: _ClassVar[int]
    FIELD_3_FIELD_NUMBER: _ClassVar[int]
    FIELD_4_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TOPRESULT_FIELD_NUMBER: _ClassVar[int]
    field_1: str
    field_2: str
    field_3: str
    field_4: str
    image: _vehicle_pb2.Image
    source: _vehicle_pb2.MediaSourceType
    topResult: bool
    def __init__(self, field_1: _Optional[str] = ..., field_2: _Optional[str] = ..., field_3: _Optional[str] = ..., field_4: _Optional[str] = ..., image: _Optional[_Union[_vehicle_pb2.Image, _Mapping]] = ..., source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., topResult: _Optional[bool] = ...) -> None: ...

class SearchResults(_message.Message):
    __slots__ = ("field_1", "field_2", "field_3", "field_4", "field_5", "field_6", "field_7", "field_8", "field_9", "field_10", "field_11", "field_12", "field_13")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    FIELD_2_FIELD_NUMBER: _ClassVar[int]
    FIELD_3_FIELD_NUMBER: _ClassVar[int]
    FIELD_4_FIELD_NUMBER: _ClassVar[int]
    FIELD_5_FIELD_NUMBER: _ClassVar[int]
    FIELD_6_FIELD_NUMBER: _ClassVar[int]
    FIELD_7_FIELD_NUMBER: _ClassVar[int]
    FIELD_8_FIELD_NUMBER: _ClassVar[int]
    FIELD_9_FIELD_NUMBER: _ClassVar[int]
    FIELD_10_FIELD_NUMBER: _ClassVar[int]
    FIELD_11_FIELD_NUMBER: _ClassVar[int]
    FIELD_12_FIELD_NUMBER: _ClassVar[int]
    FIELD_13_FIELD_NUMBER: _ClassVar[int]
    field_1: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_2: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_3: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_4: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_5: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_6: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_7: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_8: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_9: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_10: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_11: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_12: _containers.RepeatedCompositeFieldContainer[SearchItem]
    field_13: _containers.RepeatedCompositeFieldContainer[SearchItem]
    def __init__(self, field_1: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_2: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_3: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_4: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_5: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_6: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_7: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_8: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_9: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_10: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_11: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_12: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ..., field_13: _Optional[_Iterable[_Union[SearchItem, _Mapping]]] = ...) -> None: ...

class MediaSearchResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: SearchResults
    def __init__(self, results: _Optional[_Union[SearchResults, _Mapping]] = ...) -> None: ...

class PlayMediaAction(_message.Message):
    __slots__ = ("field_1", "mediaType", "source")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    MEDIATYPE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    field_1: str
    mediaType: MediaType
    source: _vehicle_pb2.MediaSourceType
    def __init__(self, field_1: _Optional[str] = ..., mediaType: _Optional[_Union[MediaType, str]] = ..., source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ...) -> None: ...

class GetUpNextQueueAction(_message.Message):
    __slots__ = ("maxItems",)
    MAXITEMS_FIELD_NUMBER: _ClassVar[int]
    maxItems: int
    def __init__(self, maxItems: _Optional[int] = ...) -> None: ...

class GetUpNextQueueResponse(_message.Message):
    __slots__ = ("items", "currentIndex", "totalCount")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    CURRENTINDEX_FIELD_NUMBER: _ClassVar[int]
    TOTALCOUNT_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[_vehicle_pb2.NowPlayingItem]
    currentIndex: int
    totalCount: int
    def __init__(self, items: _Optional[_Iterable[_Union[_vehicle_pb2.NowPlayingItem, _Mapping]]] = ..., currentIndex: _Optional[int] = ..., totalCount: _Optional[int] = ...) -> None: ...

class MediaSeek(_message.Message):
    __slots__ = ("field_2",)
    FIELD_2_FIELD_NUMBER: _ClassVar[int]
    field_2: int
    def __init__(self, field_2: _Optional[int] = ...) -> None: ...

class MediaPlaybackControl(_message.Message):
    __slots__ = ("action",)
    class Action(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ACTION_UNKNOWN: _ClassVar[MediaPlaybackControl.Action]
        LIKE: _ClassVar[MediaPlaybackControl.Action]
        UNLIKE: _ClassVar[MediaPlaybackControl.Action]
        DISLIKE: _ClassVar[MediaPlaybackControl.Action]
        SHUFFLE_ON: _ClassVar[MediaPlaybackControl.Action]
        SHUFFLE_OFF: _ClassVar[MediaPlaybackControl.Action]
        REPEAT_OFF: _ClassVar[MediaPlaybackControl.Action]
        REPEAT_TRACK: _ClassVar[MediaPlaybackControl.Action]
        REPEAT_ALL: _ClassVar[MediaPlaybackControl.Action]
    ACTION_UNKNOWN: MediaPlaybackControl.Action
    LIKE: MediaPlaybackControl.Action
    UNLIKE: MediaPlaybackControl.Action
    DISLIKE: MediaPlaybackControl.Action
    SHUFFLE_ON: MediaPlaybackControl.Action
    SHUFFLE_OFF: MediaPlaybackControl.Action
    REPEAT_OFF: MediaPlaybackControl.Action
    REPEAT_TRACK: MediaPlaybackControl.Action
    REPEAT_ALL: MediaPlaybackControl.Action
    ACTION_FIELD_NUMBER: _ClassVar[int]
    action: MediaPlaybackControl.Action
    def __init__(self, action: _Optional[_Union[MediaPlaybackControl.Action, str]] = ...) -> None: ...

class PlayFromQueueAction(_message.Message):
    __slots__ = ("field_1", "source", "containerId")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    CONTAINERID_FIELD_NUMBER: _ClassVar[int]
    field_1: str
    source: _vehicle_pb2.MediaSourceType
    containerId: str
    def __init__(self, field_1: _Optional[str] = ..., source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., containerId: _Optional[str] = ...) -> None: ...

class MediaRequestLoginUrlAction(_message.Message):
    __slots__ = ("source", "profileUuid")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PROFILEUUID_FIELD_NUMBER: _ClassVar[int]
    source: _vehicle_pb2.MediaSourceType
    profileUuid: str
    def __init__(self, source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., profileUuid: _Optional[str] = ...) -> None: ...

class MediaLoginUrlResponse(_message.Message):
    __slots__ = ("source", "loginUrl", "errorMessage", "expiresAtMs", "loginSessionId", "userCode", "profileUuid")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    LOGINURL_FIELD_NUMBER: _ClassVar[int]
    ERRORMESSAGE_FIELD_NUMBER: _ClassVar[int]
    EXPIRESATMS_FIELD_NUMBER: _ClassVar[int]
    LOGINSESSIONID_FIELD_NUMBER: _ClassVar[int]
    USERCODE_FIELD_NUMBER: _ClassVar[int]
    PROFILEUUID_FIELD_NUMBER: _ClassVar[int]
    source: _vehicle_pb2.MediaSourceType
    loginUrl: str
    errorMessage: str
    expiresAtMs: int
    loginSessionId: str
    userCode: str
    profileUuid: str
    def __init__(self, source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., loginUrl: _Optional[str] = ..., errorMessage: _Optional[str] = ..., expiresAtMs: _Optional[int] = ..., loginSessionId: _Optional[str] = ..., userCode: _Optional[str] = ..., profileUuid: _Optional[str] = ...) -> None: ...

class MediaSignOutAction(_message.Message):
    __slots__ = ("source", "profileUuid")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PROFILEUUID_FIELD_NUMBER: _ClassVar[int]
    source: _vehicle_pb2.MediaSourceType
    profileUuid: str
    def __init__(self, source: _Optional[_Union[_vehicle_pb2.MediaSourceType, str]] = ..., profileUuid: _Optional[str] = ...) -> None: ...

class AcknowledgeMediaLoginAction(_message.Message):
    __slots__ = ("loginSessionId",)
    LOGINSESSIONID_FIELD_NUMBER: _ClassVar[int]
    loginSessionId: str
    def __init__(self, loginSessionId: _Optional[str] = ...) -> None: ...

class SetMobileAppCapabilitiesAction(_message.Message):
    __slots__ = ("field_1", "appVersion")
    FIELD_1_FIELD_NUMBER: _ClassVar[int]
    APPVERSION_FIELD_NUMBER: _ClassVar[int]
    field_1: bytes
    appVersion: str
    def __init__(self, field_1: _Optional[bytes] = ..., appVersion: _Optional[str] = ...) -> None: ...
