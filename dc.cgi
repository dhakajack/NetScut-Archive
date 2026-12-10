#!/usr/local/bin/perl

#Load subroutine libraries
require("cgi-lib.pl");
require("forms-welchjj.pl");

#Load Resource File
&ReadConfig('discharge.rc');

#Generate Standard HTML headers
print &PrintHeader;
print "<HTML><BODY>";
print "<FORM Method='post' Action='/cgi-bin/welchjj/DCreport.cgi'>";

print "
<H1>Intensive Care Nursery Discharge Summary</H1>
<TABLE width=100%><!-- BEGIN MAIN TABLE -->
<TR>
<TD><HR><B>Identification</B>
  <TABLE width=100%><!-- BEGIN IDENTIFICATION -->
  <TR>
  <TD>Last Name</TD>
  <TD>First Name</TD>
  <TD>Med. Rec. No.</TD>
  <TD>DOB</TD>
  </TR>
  <TR>
  <TD><INPUT type=text name='Last Name' size=20 maxlength=20></TD>
  <TD><INPUT type=text name='First Name' size=20 maxlength=20></TD>
  <TD><INPUT type=text name='MR Number' size=20 maxlength=20></TD>
  <TD>".&Date2k('Birth')."</TD>
  </TR>
  <TR>
  <TD>D/C To</TD>
  <TD>D/C Date</TD>
  <TD>D/C Time</TD>
  <TD><INPUT type=checkbox name='Expired'>Expired</TD>
  </TR>
  <TR>
  <TD><INPUT type=text name='DC To' size=20 maxlength=80></TD>
  <TD>".&Date2k('Discharge')."</TD>
  <TD>".&TimeMilitary('Discharge')."</TD>
  <TD><INPUT type=checkbox name='Autopsy'>Autopsy</TD>
  </TR>
  </TABLE><!-- END IDENTIFICATION -->
</TD>
</TR>
<TR>
<TD>
<HR>
<B>Diagnoses</B>  
  <TABLE><!-- BEGIN DIAGNOSES -->
  <TR>
  <TD>Activity</TD>
  <TD>Diagnosis</TD>
  <TD>Status</TD>
  <TD align=center>Comment</TD>
  </TR>";

  foreach $DxIndex (1..10)
  {
    print "
    <TR>
    <TD><INPUT type=radio name='Dx Activity ".$DxIndex."' value=A>A
        <INPUT type=radio name='Dx Activity ".$DxIndex."' value=I>I
    </TD>
    <TD>";
    &DropBox('Diagnosis '.$DxIndex,@Diagnosis);
    print "
    </TD>
    <TD><INPUT type=radio name='Dx Resolution ".$DxIndex."' value=C>C
        <INPUT type=radio name='Dx Resolution ".$DxIndex."' value=R>R
    </TD>
    <TD>
    <INPUT type=text name='Dx Comment ".$DxIndex."' size=30 maxlength=30>
    </TD>
    </TR>";
  }

print "
  </TABLE><!-- END DIAGNOSES -->
</TD>
</TR>

<TR>
<TD><HR><B>Growth Parameters</B>
<TABLE width=100%><!-- BEGIN GROWTH PARAMETERS AND VITALS -->
   <TR>
   <TD>Weight (g)</TD>
   <TD>Length (cm)</TD>
   <TD>H.C. (cm)</TD>
   <TD>Temp C</TD>
   <TD>HR</TD>
   <TD>RR</TD>
   </TR>
   <TR>
   <TD><INPUT type=text name='Weight' size=5 maxlength=5></TD>
   <TD><INPUT type=text name='Length' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Head Circumference' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Temperature' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Heart Rate' size=3 maxlength=3></TD>
   <TD><INPUT type=text name='Respiratory Rate' size=3 maxlength=3></TD>
   </TR>
   <TR>
   <TD colspan=4></TD>
   <TD>Systolic</TD>
   <TD>Diastolic</TD>
   </TR>
   <TR>
   <TD colspan=4></TD>
   <TD><INPUT type=text name='BP Systolic' size=3 maxlength=3></TD>
   <TD><INPUT type=text name='BP Diastolic' size=3 maxlength=3></TD>	
   </TR>
   </TABLE><!-- END OF GROWTH PARAMETERS AND VITALS -->
</TD>
</TR>
<TR>
<TD><HR><B>Physical Exam</B>
   <TABLE><!-- BEGIN PHYSICAL EXAM -->
   <TR>
   <TD>Item</TD>
   <TD>Normal</TD>
   <TD>Comment</TD>
   </TR>";
	
#Generate Physical Exam Checklist
foreach $PE (@PEItems)
{
print"
   <TR>
   <TD>".$PE.":</TD>
   <TD><INPUT type=checkbox name='PE Normal ".$PE."'></TD>
   <TD><INPUT type=text name='PE Comment ".$PE."' size=40
       maxlength=256></TD>
   </TR>";
}
#End of Physical Exam Checklist
print "
   <TR>
   <TD colspan=3>Narrative</TD>
   </TR>
   <TR>
   <TD colspan=3><TEXTAREA name='PE Narrative' cols=60
rows=5></TEXTAREA></TD>
   </TD>
   </TR>
   </TABLE><!-- END OF PHYSICAL EXAM -->
</TD>
</TR>
<TR>
<TD><HR><B>Most Recent Laboratory Data</B>
   <TABLE width=100%><!-- BEGIN LABORATORY DATA -->
   <TR>
   <TD>Hct</TD>
   <TD>Retic</TD>
   <TD>Theo</TD>
   <TD>PKU</TD>
   <TD>[Na]</TD>
   <TD>[K]</TD>
   <TD>[Cl]</TD>
   </TR>
   <TR>
   <TD><INPUT type=text name='Hematocrit' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Reticulocyte Count' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Theophylline Level' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Metabolic Screen' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Sodium' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Potassium' size=4 maxlength=4></TD>
   <TD><INPUT type=text name='Chloride' size=4 maxlength=4></TD>
   </TR>
   <TR>
   <TD>".&Date2k('Hematocrit')."</TD>
   <TD>".&Date2k('Reticulocyte Count')."</TD>
   <TD>".&Date2k('Theophylline Level')."</TD>
   <TD>".&Date2k('Metabolic Screen')."</TD>
   <TD colspan=3>".&Date2k('Electrolytes')."</TD></TR>
   <TR><TD colspan=7>Other</TD></TR>
   <TR>
   <TD colspan=7><TEXTAREA name='Labs Other' cols=60
      rows=5></TEXTAREA></TD>
   </TD>
   </TR>
   </TABLE><!-- END OF LABORATORY DATA -->
</TD>
</TR>
<TR>
<TD><HR><B>Radiographic Procedures</B>
   <TABLE width=100%><!-- BEGIN RADIOGRAPHIC PROCEDURES -->
   <TR>
   <TD>Procedure</TD>
   <TD>Date</TD>
   <TD>Description</TD>
   </TR>";

foreach $Radiographic_Procedure (@RadProcedures)
{
   print"<TR>
         <TD>".$Radiographic_Procedure."</TD>
         <TD>".&Date2k($Radiographic_Procedure)."</TD>
         <TD><INPUT type=text name='".$Radiographic_Procedure." Result'
              size=40 maxlength=256></TD>
         </TR>";
}

print"
   </TABLE>
</TD>
</TR><!-- END OF RADIOGRAPHIC PROCEDURES -->
<TR>
<TD><HR><B>Discharge Medications</B>
   <TABLE width=100%><!-- BEGIN DISCHARGE MEDICATIONS -->
   <TR>
   <TD>Medication</TD>
   <TD>Dose</TD>
   <TD>Medication</TD>
   <TD>Dose</TD>
   </TR>";

foreach $count (1..10)
{
$odd=$count%2;
if ($odd) {print "<TR>";}
print"
   <TD>
   <INPUT type=text name='Medicine Name ".$count."' size=20 maxlength=40> 
   </TD>
   <TD>
   <INPUT type=text name='Medicine Dose ".$count."' size=20 maxlength=30>
   </TD>";
if (!$odd){print "</TR>";}
}

print "
   <TR>
   <TD colspan=3>FiO<sub>2</sub> at 
     <INPUT type=text name='O2 Percent' size=3 maxlength=3>% or 
     <INPUT type=text name='O2 Flow Rate' size=3 maxlength=3> Liters per
      minute
   </TD>
   </TR>
   </TABLE><!-- END DISCHARGE MEDICATIONS -->
</TD>
</TR>
<TR>
<TD><HR><B>Nutrition</B>
   <TABLE width=100%><!-- BEGIN NUTRITION -->
   <TR>
   <TD>Type</TD><TD>Kcal/Oz</TD><TD>Additive</TD><TD>Route</TD>
       <TD>Amount</TD><TD>Frequency</TD></TR>";

foreach $count (1..2)
   {
   print "<TR><TD>";
   &DropBox('Nutrition '.$count,@Nutrition);
   print"
   </TD>
   <TD><INPUT type=text name='Nutrition Kcal ".$count."' size=3
     maxlength=3></TD>
   <TD>";
   &DropBox('Nutrition Supplement '.$count,@Supplement);
   print
   "</TD>
   <TD>";
   &DropBox('Nutrition Route '.$count,@Route);
   print
   "</TD>
   <TD><INPUT type=text name='Nutrition Amount ".$count."' size=5 
     maxlength=5> cc</TD>
   <TD><INPUT type=text name='Nutrition Frequency ".$count."' size=5
     maxlength=5></TD>
   </TR>";
   }
   print
   "<TR>
   <TD><INPUT type=text name='Nutrition 3' size=18 maxlength=30></TD>
   <TD><INPUT type=text name='Nutrition Kcal 3' size=3 maxlength=3></TD>
   <TD><INPUT type=text name='Nutrition Supplement 3' size=18
          maxlength=30></TD>
   <TD><INPUT type=text name='Nutrition Route 3' size=3 
          maxlength=4></TD>
   <TD><INPUT type=text name='Nutrition Amount 3' size=5 
          maxlength=5></TD>
   <TD><INPUT type=text name='Nutrition Frequency 3' size=5
          maxlength=5></TD>
   </TR>	 
   </TABLE><!-- END OF NUTRITION -->
</TD>
</TR>
<TR>
<TD><HR><B>Discharge Planning</B>
   <TABLE><!-- BEGIN DISCHARGE PLANNING -->
   <TR>
   <TD><INPUT type=checkbox name='DC On Monitor'>Discharged On 
Monitor</TD>
   <TD><INPUT type=checkbox name='Social Services Involved'>
        Social Services Involved</TD>
   </TR>
   </TABLE><!-- END DISCHARGE PLANNING -->
</TD>
</TR>
<TR>
<TD><HR><B>Studies for Discharge</B>
   <TABLE width=100%><!-- BEGIN DISCHARGE STUDIES -->
   <TR>
   <TD>Study Type</TD>
   <TD>Date</TD>
   <TD>Outcome</TD>
   <TD>Comment</TD>
   </TR>
   <TR>
   <TD>";
   &DropBox('Apnea',@ApneaStudies);
   print"
   </TD>
   <TD>".&Date2k('Apnea')."</TD>
   <TD>";
   &DropBox('Apnea Outcome',@DischargeStudyOutcomes);
   print"
   </TD>
   <TD><INPUT type=text name='Apnea Comment' size=25 maxlength=256></TD>
   </TR>";

foreach $study (@Studies)
{
   print"
   <TR>
   <TD>".$study."</TD>
   <TD>".&Date2k($study)."</TD>
   <TD>";
   &DropBox($study.' Outcome',@DischargeStudyOutcomes);
   print"</TD>
   <TD><INPUT type=text name='".$study." Comment' size=25
maxlength=256></TD>
   </TR>";
}

print"
   </TABLE>
</TD>
</TR>
<TR>
<TD><HR><B>Immunizations</B>
   <TABLE><!-- BEGIN IMMUNIZATIONS -->
   <TR>
   <TD>Type</TD>
   <TD>Date</TD>
   <TD>Comment</TD>
   </TR>";

   foreach $vaccination (@Vaccinations)
   {
   print "
   <TR>
   <TD><INPUT type=checkbox name='".$vaccination."'>".$vaccination.
      "</TD>
   <TD>".&Date2k($vaccination)."</TD>
   <TD><INPUT type=text name='".$vaccination." Comment' size=40
      maxlength=256>
   </TR>";
   }
   print "
   </TABLE><!-- END IMMUNIZATIONS -->
</TD>
</TR>
<TR>
<TD><B><HR>Referral Resources Contacted</B>
   <TABLE><!-- BEGIN REFERRAL RESOURCES -->
   <TR>
   <TD>Source</TD>
   <TD>Date</TD>
   <TD>Comment</TD>
   </TR>";

   foreach $referral (@Referral)
   {
   print"<TR>
   <TD><INPUT type=checkbox name='".$referral."'>".$referral."</TD>
   <TD>".&Date2k($referral)."</TD>
   <TD><INPUT type=text name='".$referral." Comment' size=30
      maxlength=256></TD>
   </TR>";
   }
   
print "</TABLE>
</TD>
</TR>

<TR>
<TD><HR><B>Follow-Up Appointments</B>
   <TABLE width=100%><!-- BEGIN FOLLOW-UP APPOINTMENTS -->
   <TR>
   <TD>Speciality</TD>
   <TD>Name</TD>
   <TD>Phone Number</TD>
   <TD>Date</TD>
   <TD>Time</TD>
   </TR>
   <TD>PMD</TD>
   <TD><INPUT type=text name='PMD Name' size=30 maxlength=80></TD>
   <TD>".&PhoneNumber(PMD)."</TD>
   <TD>".&Date2k(PMD)."</TD>
   <TD>".&TimeMilitary(PMD)."</TD>
   </TR>";

   foreach $counter (1..4)
   {
   print "
   <TR>
   <TD><INPUT type=text name='Speciality ".$counter."' size=20
     maxlength=80></TD>
   <TD><INPUT type=text name='Speciality Name ".$counter."' size=30 
     maxlength=80></TD>
   <TD>".&PhoneNumber('Speciality Phone '.$counter)."</TD>
   <TD>".&Date2k('Speciality Date '.$counter)."</TD>
   <TD>".&TimeMilitary('Speciality Time '.$counter)."</TD>
   </TR>";
   }
print "
   </TABLE>
</TD>
</TR>   
<TR>
<TD>
<HR><B>Other Comments</B><BR>
<!-- BEGIN OTHER COMMENTS -->
   <TEXTAREA name='Other Comments' cols=60 rows=5></TEXTAREA>
</TD><!-- END OTHER COMMENTS -->
</TR>
<TR>
<TD><HR><B>Copies to:</B><BR>
   <TABLE width=100%><!-- BEGIN COPIES TO -->";
   foreach $count (1..4)
   {
   $odd=$count%2;
   if ($odd) {print "<TR>";}
   print "   
   <TD><TEXTAREA name='Copies ".$count."' rows=4 cols=40></TEXTAREA>
       <BR>
       <INPUT type=submit name='".$count."' value='Generate Report'>
   </TD>";
   if (!$odd) {print "</TR>";}
   }
   print"
   </TABLE><!-- END COPIES TO -->
</TD>
</TR>
<TR>
<TD><HR><B>Signature</B>
   <TABLE>
   <TR>
   <TD>Discharge Summary Completed By:</TD>
   <TD><INPUT type=text name='DC Summary Author' size=30
      maxlength=60></TD>
   </TR>
   <TR>
   <TD>Discharge Summary Completed On:</TD>
   <TD>".&Date2k('DC Summary')."</TD>
   </TR>
   </TABLE>
</TD>
</TR>
<TR>
<TD>
   <TABLE width=100%><!-- BEGIN BUTTONS -->
   <TR>
   <TD><INPUT type=Submit name='Submit'></TD>
   <TD><INPUT type=Submit name='Report' value='Generate Onscreen 
Report'></TD>
   <TD><INPUT type=Reset></TD>
   </TR>
   </TABLE>
</TD>
</TR>
</TABLE><!-- END MAIN TABLE -->
</FORM></BODY></HTML>";
