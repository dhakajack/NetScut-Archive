#!/usr/bin/perl
#find_systems.pl find stellar systems according to search parameters
#Copyright (C) 1999 by John J. Welch
#This program is free software; you can redistribute it and/or
#modify it under the terms of version 2 of the the GNU General Public
#License as published by the Free Software Foundation.  This program is
#distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
#without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
#PARTICULAR PURPOSE.  See the GNU General Public License for more details.
#The GNU General Public license can be obtained from the Free Software
#Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307,
#USA.

#Load subroutine libaries
push @INC,"/usr/u/k/kontakt/public-web/cgi-bin";
require("cgi-lib.pl");

#dummies to hold what will later be CGI values:
$present_system="Sol";

#Date Structures
package System;
sub new 
{
          my $type = shift;
          my @params = @_;
          my $self = {};
          $self->{'name'}   = $params[0];
     	  $self->{'spectrum'} = $params[1];		
          $self->{'mass'}    = $params[2];
          $self->{'x'} = $params[3]; 
          $self->{'y'} = $params[4];
          $self->{'z'} = $params[5];
          bless $self, $type;
}

package main;

sub RangeXYZ ()
{
my ($x1,$y1,$z1,$x2,$y2,$z2) = @_;
return (sqrt(($x2-$x1)**2 + ($y2-$y1)**2 + ($z2-$z1)**2));
}

sub FindBase ()
{
open (INFILE, "systems.rc");
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my (@one_line) = split /,/;
  if ($one_line[0] eq $input{'base'})
     {
     $input{'x'} = $one_line[7];
     $input{'y'} = $one_line[8];
     $input{'z'} = $one_line[9];
     close(INFILE);
     return(1);
     }
  }
close(INFILE);     
return(0);
}

sub CantFindBase
{
print &PrintHeader;
print <<"ENDOFERROR";
<HTML>
<HEAD></HEAD>
<BODY>
<STYLE TYPE="text/css">
<!--
td {color:blue;font-size:8pt;font-family:sans-serif;}
 -->
</STYLE>
<TABLE height=100% width=100%><TR><TD align=center>
CANNOT LOCATE THE SPECIFIED STAR SYSTEM<BR>
FROM WHICH TO MEASURE THE RADIUS<BR>
<P>
<B>PLEASE RESUBMIT<B>
</TD></TR>
</TABLE>
</BODY>
</HTML>
ENDOFERROR

return();
}

#Read the stellar system database and list systems fitting chosen criteria
sub CompileList
{
  $index=0;
  open (INFILE, "systems.rc");
  $one_system = new System;
  while (<INFILE>)
  {
  if (substr($_,0,1) eq '#'){next}        
  chop;
  my (@one_line) = split /,/;
  $one_system = new System($one_line[0],$one_line[3],$one_line[4],$one_line[7],$one_line[8],$one_line[9]);
  
  if ($input{'name'})
    {
    if ($input{'name'} =~ /\*/)
      {
      ($scanstring) = split /\*/, $input{'name'};
      if(!(grep /^$scanstring/, $one_system->{'name'}))
      	{next;}
      }
    elsif (!($one_system->{'name'} eq $input{'name'})){next;}
    }   
  if ($input{'spectrum'})
     {if (!($one_system->{'spectrum'} eq $input{'spectrum'})
          && !($input{'spectrum'} eq "ANY")){next;}}
  if ($input{'mass_hi'} || $input{'mass_lo'})
     {
     if (!$input{'mass_hi'}){$input{'mass_hi'} = 10000;}
     if (!$input{'mass_lo'}){$input{'mass_lo'} = 0;}
     if ($one_system->{'mass'} > $input{'mass_hi'} || $one_system->{'mass'} < $input{'mass_lo'}){next;}}
  if ($input{'radius'})
     {if (&RangeXYZ($input{'x'},$input{'y'},$input{'z'},$one_system->{'x'},$one_system->{'y'},$one_system->{'z'}) > 
          $input{'radius'}){next;}}
  $results[$index++] = $one_system;
  }
  close(INFILE); 
  return();
}


sub DisplayList()
{
print &PrintHeader;
print "<HEAD></HEAD><BODY>
<STYLE TYPE='text/css'>
<!--
td {color:blue;font-size:8pt;font-family:sans-serif;}
 -->
</STYLE>
<TABLE width=100%>";
print "<TR><TD colspan=4><B>",
($#results==-1?"NO":$#results+1),
($#results<1?" RESULT":" RESULTS"),
" MATCHING SPECIFIED CRITERIA</B></TD></TR>";
print "<TR><TD>Name</TD><TD>Spectrum</TD><TD>Mass (x Sol)</TD><TD>Range (LY)</TD></TR>";
print "<TR><TD colspan=4><HR></TD></TR>";
foreach $xtm (@results)
  {
   $link = $xtm->{'name'};
   $link =~ s/\+/%2B/g;
   $link =~ s/ /+/g;
   print "<TR><TD>
   <a href=system_info.cgi?system=$link target=mid_left>",$xtm->{'name'},"
   </A></TD><TD>",$xtm->{'spectrum'},"</TD><TD>",$xtm->{'mass'},
   	  "</TD><TD>";
   	  
   printf ("%4.1f",&RangeXYZ($input{'x'},$input{'y'},$input{'z'},$xtm->{'x'},$xtm->{'y'},$xtm->{'z'}));
   print  "</TD></TR>\n";
   }
print "</TABLE></BODY></HTML>";
return();
}

#main
&ReadParse(*input);
if ($input{'base'})
   {
   if(!(&FindBase()))
   	{&CantFindBase();
   	 exit;}
   }
&CompileList();
&DisplayList();
