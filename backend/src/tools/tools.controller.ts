import { Body, Controller, Get, Param, Post, UseGuards } from "@nestjs/common";
import { ApiBearerAuth, ApiTags } from "@nestjs/swagger";
import { JwtAuthGuard } from "../common/jwt-auth.guard";
import { ExecuteToolDto } from "./dto/execute-tool.dto";
import { ExecuteAnalyticsDto } from "./dto/execute-analytics.dto";
import { InspectPinDto } from "./dto/inspect-pin.dto";
import { ToolsService } from "./tools.service";

@ApiTags("domain tools")
@ApiBearerAuth()
@UseGuards(JwtAuthGuard)
@Controller("tools")
export class ToolsController {
  constructor(private readonly tools: ToolsService) {}

  @Get("catalog") catalog() { return this.tools.catalog(); }
  @Post("execute") execute(@Body() dto: ExecuteToolDto) { return this.tools.execute(dto.tool, dto.input); }
  @Post("pinterest/inspect")
  inspectPinterestPin(@Body() dto: InspectPinDto) { return this.tools.inspectPinterestPin(dto.pinUrl, dto.authorizedUse); }

  @Post("analytics/:action") analytics(@Param("action") action: string, @Body() dto: ExecuteAnalyticsDto) {
    return this.tools.executeAnalytics(action, dto.data);
  }
}
