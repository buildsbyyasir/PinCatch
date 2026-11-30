import { IsBoolean, IsString, IsUrl, MaxLength, MinLength } from "class-validator";
export class InspectPinDto {
  @IsUrl({ protocols: ["https"], require_protocol: true })
  @MaxLength(2048)
  pinUrl!: string;
  @IsBoolean()
  authorizedUse!: boolean;
}
