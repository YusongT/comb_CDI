void c_e_b_sf_70_nominal_log()
{
//=========Macro generated from canvas: c_e_b_sf_70_nominal_log/
//=========  (Thu Jul 18 10:02:36 2019) by ROOT version 6.12/06
   TCanvas *c_e_b_sf_70_nominal_log = new TCanvas("c_e_b_sf_70_nominal_log", "",832,518,700,508);
   c_e_b_sf_70_nominal_log->SetHighLightColor(2);
   c_e_b_sf_70_nominal_log->Range(1.001866,0.7291139,2.87164,1.172152);
   c_e_b_sf_70_nominal_log->SetFillColor(0);
   c_e_b_sf_70_nominal_log->SetBorderMode(0);
   c_e_b_sf_70_nominal_log->SetBorderSize(2);
   c_e_b_sf_70_nominal_log->SetLogx();
   c_e_b_sf_70_nominal_log->SetTickx(1);
   c_e_b_sf_70_nominal_log->SetTicky(1);
   c_e_b_sf_70_nominal_log->SetLeftMargin(0.16);
   c_e_b_sf_70_nominal_log->SetRightMargin(0.05);
   c_e_b_sf_70_nominal_log->SetTopMargin(0.05);
   c_e_b_sf_70_nominal_log->SetBottomMargin(0.16);
   c_e_b_sf_70_nominal_log->SetFrameBorderMode(0);
   c_e_b_sf_70_nominal_log->SetFrameBorderMode(0);
   Double_t xAxis1[10] = {20, 30, 40, 60, 85, 110, 140, 175, 250, 600}; 
   
   TH1D *sf_b_70_Postfit__1 = new TH1D("sf_b_70_Postfit__1","",9, xAxis1);
   sf_b_70_Postfit__1->SetBinContent(1,0.9515079);
   sf_b_70_Postfit__1->SetBinContent(2,0.9801777);
   sf_b_70_Postfit__1->SetBinContent(3,0.9779776);
   sf_b_70_Postfit__1->SetBinContent(4,0.9886004);
   sf_b_70_Postfit__1->SetBinContent(5,1.004478);
   sf_b_70_Postfit__1->SetBinContent(6,0.9922363);
   sf_b_70_Postfit__1->SetBinContent(7,0.9993348);
   sf_b_70_Postfit__1->SetBinContent(8,1.003581);
   sf_b_70_Postfit__1->SetBinContent(9,0.972154);
   sf_b_70_Postfit__1->SetBinError(1,0.03490209);
   sf_b_70_Postfit__1->SetBinError(2,0.01699572);
   sf_b_70_Postfit__1->SetBinError(3,0.007283754);
   sf_b_70_Postfit__1->SetBinError(4,0.005447654);
   sf_b_70_Postfit__1->SetBinError(5,0.005857937);
   sf_b_70_Postfit__1->SetBinError(6,0.006387045);
   sf_b_70_Postfit__1->SetBinError(7,0.008297631);
   sf_b_70_Postfit__1->SetBinError(8,0.01089571);
   sf_b_70_Postfit__1->SetBinError(9,0.02708222);
   sf_b_70_Postfit__1->SetMinimum(0.8);
   sf_b_70_Postfit__1->SetMaximum(1.15);
   sf_b_70_Postfit__1->SetEntries(9);
   sf_b_70_Postfit__1->SetDirectory(0);
   sf_b_70_Postfit__1->SetStats(0);
   sf_b_70_Postfit__1->SetLineWidth(2);
   sf_b_70_Postfit__1->SetMarkerStyle(20);
   sf_b_70_Postfit__1->SetMarkerSize(1.2);
   sf_b_70_Postfit__1->GetXaxis()->SetTitle("Jet p_{T} [GeV]");
   sf_b_70_Postfit__1->GetXaxis()->SetRange(1,9);
   sf_b_70_Postfit__1->GetXaxis()->SetMoreLogLabels();
   sf_b_70_Postfit__1->GetXaxis()->SetLabelFont(42);
   sf_b_70_Postfit__1->GetXaxis()->SetLabelSize(0.06);
   sf_b_70_Postfit__1->GetXaxis()->SetTitleSize(0.06);
   sf_b_70_Postfit__1->GetXaxis()->SetTitleOffset(1.2);
   sf_b_70_Postfit__1->GetXaxis()->SetTitleFont(42);
   sf_b_70_Postfit__1->GetYaxis()->SetTitle("b-jet tagging efficiency SF");
   sf_b_70_Postfit__1->GetYaxis()->SetNdivisions(507);
   sf_b_70_Postfit__1->GetYaxis()->SetLabelFont(42);
   sf_b_70_Postfit__1->GetYaxis()->SetLabelSize(0.06);
   sf_b_70_Postfit__1->GetYaxis()->SetTitleSize(0.06);
   sf_b_70_Postfit__1->GetYaxis()->SetTitleOffset(1.17);
   sf_b_70_Postfit__1->GetYaxis()->SetTitleFont(42);
   sf_b_70_Postfit__1->GetZaxis()->SetLabelFont(42);
   sf_b_70_Postfit__1->GetZaxis()->SetLabelSize(0.05);
   sf_b_70_Postfit__1->GetZaxis()->SetTitleSize(0.05);
   sf_b_70_Postfit__1->GetZaxis()->SetTitleFont(42);
   sf_b_70_Postfit__1->Draw("Axis");
   
   Double_t g_e_b_sf_70_er_background_fx3001[9] = {
   25.41073,
   35.09646,
   49.70638,
   71.55194,
   96.30933,
   123.128,
   154.7477,
   201.1495,
   297.1793};
   Double_t g_e_b_sf_70_er_background_fy3001[9] = {
   0.9515079,
   0.9801777,
   0.9779776,
   0.9886004,
   1.004478,
   0.9922363,
   0.9993348,
   1.003581,
   0.972154};
   Double_t g_e_b_sf_70_er_background_felx3001[9] = {
   5.410733,
   5.096457,
   9.706384,
   11.55194,
   11.30933,
   13.12799,
   14.74774,
   26.14949,
   47.17926};
   Double_t g_e_b_sf_70_er_background_fely3001[9] = {
   0.07281352,
   0.02958514,
   0.01395359,
   0.01099216,
   0.01017593,
   0.01098632,
   0.01345706,
   0.01459912,
   0.03038476};
   Double_t g_e_b_sf_70_er_background_fehx3001[9] = {
   4.589267,
   4.903543,
   10.29362,
   13.44806,
   13.69067,
   16.87201,
   20.25226,
   48.85051,
   302.8207};
   Double_t g_e_b_sf_70_er_background_fehy3001[9] = {
   0.07281352,
   0.02958514,
   0.01395359,
   0.01099216,
   0.01017593,
   0.01098632,
   0.01345706,
   0.01459912,
   0.03038476};
   TGraphAsymmErrors *grae = new TGraphAsymmErrors(9,g_e_b_sf_70_er_background_fx3001,g_e_b_sf_70_er_background_fy3001,g_e_b_sf_70_er_background_felx3001,g_e_b_sf_70_er_background_fehx3001,g_e_b_sf_70_er_background_fely3001,g_e_b_sf_70_er_background_fehy3001);
   grae->SetName("g_e_b_sf_70_er_background");
   grae->SetTitle("");

   Int_t ci;      // for color index setting
   TColor *color; // for color definition with alpha
   ci = TColor::GetColor("#99cc99");
   grae->SetFillColor(ci);

   ci = TColor::GetColor("#99cc99");
   grae->SetLineColor(ci);
   grae->SetMarkerStyle(20);
   grae->SetMarkerSize(1.2);
   
   TH1F *Graph_g_e_b_sf_70_er_background3001 = new TH1F("Graph_g_e_b_sf_70_er_background3001","",100,18,658);
   Graph_g_e_b_sf_70_er_background3001->SetMinimum(0.8641317);
   Graph_g_e_b_sf_70_er_background3001->SetMaximum(1.038884);
   Graph_g_e_b_sf_70_er_background3001->SetDirectory(0);
   Graph_g_e_b_sf_70_er_background3001->SetStats(0);

   ci = TColor::GetColor("#000099");
   Graph_g_e_b_sf_70_er_background3001->SetLineColor(ci);
   Graph_g_e_b_sf_70_er_background3001->GetXaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_er_background3001->GetXaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetXaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetXaxis()->SetTitleFont(42);
   Graph_g_e_b_sf_70_er_background3001->GetYaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_er_background3001->GetYaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetYaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetYaxis()->SetTitleOffset(0);
   Graph_g_e_b_sf_70_er_background3001->GetYaxis()->SetTitleFont(42);
   Graph_g_e_b_sf_70_er_background3001->GetZaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_er_background3001->GetZaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetZaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_er_background3001->GetZaxis()->SetTitleFont(42);
   grae->SetHistogram(Graph_g_e_b_sf_70_er_background3001);
   
   grae->Draw("2");
   TLine *line = new TLine(20,1,600,1);

   ci = TColor::GetColor("#000000");
   line->SetLineColor(ci);
   line->SetLineStyle(2);
   line->Draw();
   
   Double_t g_e_b_sf_70_nominal_fx3002[9] = {
   25.41073,
   35.09646,
   49.70638,
   71.55194,
   96.30933,
   123.128,
   154.7477,
   201.1495,
   297.1793};
   Double_t g_e_b_sf_70_nominal_fy3002[9] = {
   0.9515079,
   0.9801777,
   0.9779776,
   0.9886004,
   1.004478,
   0.9922363,
   0.9993348,
   1.003581,
   0.972154};
   Double_t g_e_b_sf_70_nominal_felx3002[9] = {
   5.410733,
   5.096457,
   9.706384,
   11.55194,
   11.30933,
   13.12799,
   14.74774,
   26.14949,
   47.17926};
   Double_t g_e_b_sf_70_nominal_fely3002[9] = {
   0.03490209,
   0.01699572,
   0.007283754,
   0.005447654,
   0.005857937,
   0.006387045,
   0.008297631,
   0.01089571,
   0.02708222};
   Double_t g_e_b_sf_70_nominal_fehx3002[9] = {
   4.589267,
   4.903543,
   10.29362,
   13.44806,
   13.69067,
   16.87201,
   20.25226,
   48.85051,
   302.8207};
   Double_t g_e_b_sf_70_nominal_fehy3002[9] = {
   0.03490209,
   0.01699572,
   0.007283754,
   0.005447654,
   0.005857937,
   0.006387045,
   0.008297631,
   0.01089571,
   0.02708222};
   grae = new TGraphAsymmErrors(9,g_e_b_sf_70_nominal_fx3002,g_e_b_sf_70_nominal_fy3002,g_e_b_sf_70_nominal_felx3002,g_e_b_sf_70_nominal_fehx3002,g_e_b_sf_70_nominal_fely3002,g_e_b_sf_70_nominal_fehy3002);
   grae->SetName("g_e_b_sf_70_nominal");
   grae->SetTitle("");
   grae->SetFillColor(1);
   grae->SetLineWidth(2);
   grae->SetMarkerStyle(20);
   grae->SetMarkerSize(1.2);
   
   TH1F *Graph_g_e_b_sf_70_nominal3002 = new TH1F("Graph_g_e_b_sf_70_nominal3002","",100,18,658);
   Graph_g_e_b_sf_70_nominal3002->SetMinimum(0.9068187);
   Graph_g_e_b_sf_70_nominal3002->SetMaximum(1.024264);
   Graph_g_e_b_sf_70_nominal3002->SetDirectory(0);
   Graph_g_e_b_sf_70_nominal3002->SetStats(0);

   ci = TColor::GetColor("#000099");
   Graph_g_e_b_sf_70_nominal3002->SetLineColor(ci);
   Graph_g_e_b_sf_70_nominal3002->GetXaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_nominal3002->GetXaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetXaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetXaxis()->SetTitleFont(42);
   Graph_g_e_b_sf_70_nominal3002->GetYaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_nominal3002->GetYaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetYaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetYaxis()->SetTitleOffset(0);
   Graph_g_e_b_sf_70_nominal3002->GetYaxis()->SetTitleFont(42);
   Graph_g_e_b_sf_70_nominal3002->GetZaxis()->SetLabelFont(42);
   Graph_g_e_b_sf_70_nominal3002->GetZaxis()->SetLabelSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetZaxis()->SetTitleSize(0.035);
   Graph_g_e_b_sf_70_nominal3002->GetZaxis()->SetTitleFont(42);
   grae->SetHistogram(Graph_g_e_b_sf_70_nominal3002);
   
   grae->Draw("PZ");
   Double_t xAxis2[10] = {20, 30, 40, 60, 85, 110, 140, 175, 250, 600}; 
   
   TH1D *sf_b_70_Postfit__2 = new TH1D("sf_b_70_Postfit__2","",9, xAxis2);
   sf_b_70_Postfit__2->SetBinContent(1,0.9515079);
   sf_b_70_Postfit__2->SetBinContent(2,0.9801777);
   sf_b_70_Postfit__2->SetBinContent(3,0.9779776);
   sf_b_70_Postfit__2->SetBinContent(4,0.9886004);
   sf_b_70_Postfit__2->SetBinContent(5,1.004478);
   sf_b_70_Postfit__2->SetBinContent(6,0.9922363);
   sf_b_70_Postfit__2->SetBinContent(7,0.9993348);
   sf_b_70_Postfit__2->SetBinContent(8,1.003581);
   sf_b_70_Postfit__2->SetBinContent(9,0.972154);
   sf_b_70_Postfit__2->SetBinError(1,0.03490209);
   sf_b_70_Postfit__2->SetBinError(2,0.01699572);
   sf_b_70_Postfit__2->SetBinError(3,0.007283754);
   sf_b_70_Postfit__2->SetBinError(4,0.005447654);
   sf_b_70_Postfit__2->SetBinError(5,0.005857937);
   sf_b_70_Postfit__2->SetBinError(6,0.006387045);
   sf_b_70_Postfit__2->SetBinError(7,0.008297631);
   sf_b_70_Postfit__2->SetBinError(8,0.01089571);
   sf_b_70_Postfit__2->SetBinError(9,0.02708222);
   sf_b_70_Postfit__2->SetMinimum(0.8);
   sf_b_70_Postfit__2->SetMaximum(1.15);
   sf_b_70_Postfit__2->SetEntries(9);
   sf_b_70_Postfit__2->SetDirectory(0);
   sf_b_70_Postfit__2->SetStats(0);
   sf_b_70_Postfit__2->SetLineWidth(2);
   sf_b_70_Postfit__2->SetMarkerStyle(20);
   sf_b_70_Postfit__2->SetMarkerSize(1.2);
   sf_b_70_Postfit__2->GetXaxis()->SetTitle("Jet p_{T} [GeV]");
   sf_b_70_Postfit__2->GetXaxis()->SetRange(1,9);
   sf_b_70_Postfit__2->GetXaxis()->SetMoreLogLabels();
   sf_b_70_Postfit__2->GetXaxis()->SetLabelFont(42);
   sf_b_70_Postfit__2->GetXaxis()->SetLabelSize(0.06);
   sf_b_70_Postfit__2->GetXaxis()->SetTitleSize(0.06);
   sf_b_70_Postfit__2->GetXaxis()->SetTitleOffset(1.2);
   sf_b_70_Postfit__2->GetXaxis()->SetTitleFont(42);
   sf_b_70_Postfit__2->GetYaxis()->SetTitle("b-jet tagging efficiency SF");
   sf_b_70_Postfit__2->GetYaxis()->SetNdivisions(507);
   sf_b_70_Postfit__2->GetYaxis()->SetLabelFont(42);
   sf_b_70_Postfit__2->GetYaxis()->SetLabelSize(0.06);
   sf_b_70_Postfit__2->GetYaxis()->SetTitleSize(0.06);
   sf_b_70_Postfit__2->GetYaxis()->SetTitleOffset(1.17);
   sf_b_70_Postfit__2->GetYaxis()->SetTitleFont(42);
   sf_b_70_Postfit__2->GetZaxis()->SetLabelFont(42);
   sf_b_70_Postfit__2->GetZaxis()->SetLabelSize(0.05);
   sf_b_70_Postfit__2->GetZaxis()->SetTitleSize(0.05);
   sf_b_70_Postfit__2->GetZaxis()->SetTitleFont(42);
   sf_b_70_Postfit__2->Draw("AXISSAME");
   
   TPaveText *pt = new TPaveText(0.210602,0.846316,0.330946,0.913684,"brNDC");
   pt->SetBorderSize(0);
   pt->SetFillColor(0);
   pt->SetTextFont(72);
   pt->SetTextSize(0.0631579);
   TText *pt_LaTex = pt->AddText("ATLAS");
   pt->Draw();
   
   pt = new TPaveText(0.363897,0.848421,0.484241,0.915789,"brNDC");
   pt->SetBorderSize(0);
   pt->SetFillColor(0);
   pt->SetTextFont(42);
   pt->SetTextSize(0.0631579);
   pt->Draw();
   
   pt = new TPaveText(0.504298,0.8466387,0.6103152,0.9138655,"brNDC");
   pt->SetBorderSize(0);
   pt->SetFillColor(0);
   pt->SetTextFont(42);
   pt->SetTextSize(0.0631579);
   pt_LaTex = pt->AddText("#sqrt{s} = 13 TeV, 80.5 fb^{ -1}");
   pt->Draw();
   
   pt = new TPaveText(0.3982808,0.7226891,0.517192,0.8466387,"brNDC");
   pt->SetBorderSize(0);
   pt->SetFillColor(0);
   pt->SetTextFont(42);
   pt->SetTextSize(0.0631579);
   pt_LaTex = pt->AddText("MV2,  #varepsilon_{b} = 70% single-cut OP");
   pt->Draw();
   
   TLegend *leg = new TLegend(0.352436,0.208861,0.62894,0.333333,NULL,"brNDC");
   leg->SetBorderSize(0);
   leg->SetTextSize(0.0547368);
   leg->SetLineColor(1);
   leg->SetLineStyle(1);
   leg->SetLineWidth(1);
   leg->SetFillColor(0);
   leg->SetFillStyle(1001);
   TLegendEntry *entry=leg->AddEntry("sf_b_70_Postfit","Scale factor (stat. unc.)","LPE");
   entry->SetLineColor(1);
   entry->SetLineStyle(1);
   entry->SetLineWidth(2);
   entry->SetMarkerColor(1);
   entry->SetMarkerStyle(20);
   entry->SetMarkerSize(1.2);
   entry->SetTextFont(42);
   entry=leg->AddEntry("g_e_b_sf_70_er_background","Scale factor (total unc.)","F");

   ci = TColor::GetColor("#99cc99");
   entry->SetFillColor(ci);
   entry->SetFillStyle(1001);

   ci = TColor::GetColor("#99cc99");
   entry->SetLineColor(ci);
   entry->SetLineStyle(1);
   entry->SetLineWidth(1);
   entry->SetMarkerColor(1);
   entry->SetMarkerStyle(21);
   entry->SetMarkerSize(1);
   entry->SetTextFont(42);
   leg->Draw();
   c_e_b_sf_70_nominal_log->Modified();
   c_e_b_sf_70_nominal_log->cd();
   c_e_b_sf_70_nominal_log->SetSelected(c_e_b_sf_70_nominal_log);
}
